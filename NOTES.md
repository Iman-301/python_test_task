# Notes

## Assumptions Made

### Task 1 — Average Order Value
1. Negative order amounts are considered invalid and are skipped
2. When no valid orders exist, returning 0.0 is preferable to raising an exception
3. `order["amount"]` should be convertible to float (int, float, or numeric string)
4. Orders with missing "status" or "amount" keys should be skipped rather than causing errors

### Task 2 — Count Valid Emails
1. Email validation uses a simplified RFC 5322 regex; for production, `email-validator` library would be better
2. Case-insensitive email matching is assumed (local part may be case-sensitive per RFC)
3. Internationalized domain names (IDN) are not handled by the regex pattern
4. Duplicate emails are counted multiple times (business requirement dependent)

### Task 3 — Aggregate Valid Measurements
1. `None` values represent missing data and should be ignored
2. Non-numeric values should be silently skipped rather than raising errors
3. Empty or all-invalid input should return 0.0 rather than raising exceptions
4. Scientific notation strings (e.g., "1e3") are acceptable numeric inputs

## Known Limitations

### Task 1
- Does not distinguish between different cancellation reasons
- No support for currency conversion or localization
- Large datasets may have floating-point precision issues

### Task 2
- Regex pattern may reject valid but unusual email formats
- Does not validate domain existence or MX records
- No handling of email aliases (plus addressing: user+tag@domain.com)
- Unicode characters in emails are not supported

### Task 3
- Very large numbers may cause float overflow
- No handling of NaN or Infinity values from float conversion
- Performance could be improved for large datasets with many None values
- No support for decimal.Decimal for financial precision

## Alternative Approaches Considered

### Task 1
- **Using Decimal for monetary precision**: Rejected due to added complexity for this exercise
- **Raising specific exceptions**: Considered but chose to fail gracefully for better UX
- **Logging skipped orders**: Would be valuable for debugging but omitted for simplicity

### Task 2
- **Using `email-validator` library**: More accurate but requires external dependency
- **DNS validation**: Would check domain existence but adds network I/O and latency
- **Deduplication**: Considered adding a set to track unique emails but kept original behavior

### Task 3
- **Using statistics.mean()**: Simpler but less control over None handling
- **Separate filtering and averaging functions**: Better separation of concerns but more complex
- **Returning None instead of 0.0**: More explicit about "no data" but breaks numerical chaining