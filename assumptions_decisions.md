# Assumptions and Decisions

1. The supplied data dictionary defines the six fields but does not specify engineering units or sensor-specific physical minimum/maximum limits.
2. `sample_id`, `timestamp`, `sensor`, `value`, `threshold`, and `status` are required and must not be blank.
3. Accepted sensor labels are `voltage`, `current`, and `temperature`, based on the supplied project context.
4. Accepted status labels are `open`, `pending`, and `closed`, based on the preceding simulator logic and supplied sample values.
5. Timestamps must be parseable ISO-8601 date/time strings.
6. Values and thresholds must be numeric and non-negative. The non-negative rule is a documented validation assumption, not a physical calibration specification from the supplied dictionary.
7. Firmware state is `ALERT` when `value > threshold`; otherwise it is `NORMAL`. Equality is treated as `NORMAL`.
8. A value above threshold is a valid reading that triggers ALERT; it is not automatically treated as malformed input.
9. Empty input, missing required values, and negative values are tested using synthetic cases. The supplied source CSV is preserved unchanged.
10. This is a software simulation only. It does not validate real sensors, calibration, electrical safety, sampling rate, hardware timing, or sensor-specific operating ranges.
