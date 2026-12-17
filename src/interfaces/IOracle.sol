// SPDX-License-Identifier: MIT
pragma solidity >=0.8.0;

/// @title IOracle
/// @author Morpho Labs
/// @custom:contact security@morpho.org
/// @notice Interface that oracles used by Morpho must implement.
/// @dev It is the user's responsibility to select markets with safe oracles.
interface IOracle {
    /// @notice Returns the price of 1 asset of collateral token quoted in 1 asset of loan token, scaled by 1e36.
    /// @dev It corresponds to the price of 10**(collateral token decimals) assets of collateral token quoted in
    /// 10**(loan token decimals) assets of loan token with `36 + loan token decimals - collateral token decimals`
    /// decimals of precision.
    /// @dev The oracle should not re-enter Morpho, even through view functions. For example, during `borrow`,
    /// total borrow assets can exceed total supply assets until Morpho checks liquidity.
    function price() external view returns (uint256);
}
