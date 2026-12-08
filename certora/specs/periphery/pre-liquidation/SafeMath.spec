// SPDX-License-Identifier: MIT

definition WAD() returns mathint = 10 ^ 18;

function summaryWMulDown(mathint x, mathint y) returns mathint {
    return (x * y) / WAD();
}

function summaryWDivDown(mathint x, mathint y) returns mathint {
    return (x * WAD()) / y;
}

function summaryWDivUp(mathint x, mathint y) returns mathint {
    return (x * WAD() + (y - 1)) / y;
}

// Check that LTV <= LLTV is equivalent to borrowed <= (collateralQuoted * LLTV) / WAD.
rule ltvAgainstLltvEquivalentCheck() {
    uint256 borrowed;
    uint256 collateralQuoted;
    uint256 lltv;

    require collateralQuoted > 0, "safe because the implementation would revert, see rule zeroCollateralQuotedReverts";

    mathint ltv = summaryWDivUp(borrowed, collateralQuoted);

    assert ltv <= lltv <=> borrowed <= summaryWMulDown(collateralQuoted, lltv);
}

// Check that substracting the PRE_LLTV to LTV wont underflow.
rule ltvAgainstPreLltvEquivalentCheck() {
    uint256 borrowed;
    uint256 collateralQuoted;
    uint256 preLltv;

    require collateralQuoted > 0, "safe because the implementation would revert, see rule zeroCollateralQuotedReverts";

    mathint ltv = summaryWDivUp(borrowed, collateralQuoted);

    assert ltv > preLltv <=> borrowed > summaryWMulDown(collateralQuoted, preLltv);
}

// Check that the computed preLIF is between preLIF1 and preLIF2.
rule preLIFBounds() {
    uint256 ltv;
    uint256 preLltv;
    uint256 lltv;
    uint256 preLIF1;
    uint256 preLIF2;

    require preLltv < lltv, "safe because the constructor enforces it, see ConsistentInstantiation.spec";
    require preLIF1 <= preLIF2, "safe because the constructor enforces it, see ConsistentInstantiation.spec";
    require preLltv < ltv, "safe because the implementation would revert otherwise, see rule ltvAgainstPreLltvEquivalentCheck";
    require ltv <= lltv, "safe because the implementation would revert otherwise, see rule ltvAgainstLltvEquivalentCheck";

    mathint quotient = summaryWDivDown(ltv - preLltv, lltv - preLltv);
    mathint preLIF = summaryWMulDown(quotient, preLIF2 - preLIF1) + preLIF1;

    assert preLIF1 <= preLIF && preLIF <= preLIF2;
}
