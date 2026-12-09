// SPDX-License-Identifier: MIT

import "ConsistentInstantiation.spec";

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

// Check that the computed preLIF is between PRE_LIF_1 and PRE_LIF_2.
rule preLIFBounds() {
    uint256 ltv;

    requireInvariant preLltvConsistent();
    requireInvariant preLIFConsistent();

    require currentContract.PRE_LLTV < ltv, "safe because the implementation would revert otherwise, see rule ltvAgainstPreLltvEquivalentCheck";
    require ltv <= currentContract.LLTV, "safe because the implementation would revert otherwise, see rule ltvAgainstLltvEquivalentCheck";

    uint256 quotient = summaryWDivDown(require_uint256(ltv - currentContract.PRE_LLTV), require_uint256(currentContract.LLTV - currentContract.PRE_LLTV));
    uint256 preLIF = require_uint256(summaryWMulDown(quotient, require_uint256(currentContract.PRE_LIF_2 - currentContract.PRE_LIF_1)) + currentContract.PRE_LIF_1);

    assert currentContract.PRE_LIF_1 <= preLIF && preLIF <= currentContract.PRE_LIF_2;
}
