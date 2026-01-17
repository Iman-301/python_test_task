def average_valid_measurements(values):
    """
    Calculate average of valid numeric measurements, ignoring None values.
    Returns 0.0 if no valid measurements exist.
    """
    if values is None or not isinstance(values, (list, tuple)):
        return 0.0  # or raise ValueError
    
    total = 0.0
    valid_count = 0
    
    for v in values:
        if v is None:
            continue
        
        try:
            # Convert to float, handles int, float, numeric strings
            numeric_value = float(v)
            total += numeric_value
            valid_count += 1
        except (ValueError, TypeError):
            # Skip non-convertible values
            continue
    
    if valid_count == 0:
        return 0.0
    
    return total / valid_count