skills:
  - name: classify_complaint
    description: Classifies a single complaint row to assign taxonomy, priority, reasoning, and review flags.
    input: Dictionary representation of a complaint.
    output: Dictionary mapping with keys category, priority, reason, and flag.
    error_handling: Total ambiguity maps to Other category and NEEDS_REVIEW flag.

  - name: batch_classify
    description: Iterates row by row classifying from a CSV and writes the output back to a designated results CSV.
    input: string representing input path, string representing output path.
    output: writes out to output path.
    error_handling: Handles empty cell missing values correctly with placeholders.
