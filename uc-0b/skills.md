skills:
  - name: retrieve_policy
    description: loads a .txt policy file and parses content into structured numbered section key-value pairs.
    input: String path to the input text file.
    output: Dictionary mapping clause strings (e.g., "2.3") to exact string contents.
    error_handling: Raises explicitly if file is missing or formatted unexpectedly.

  - name: summarize_policy
    description: Takes structured clauses and produces a fully compliant summary strictly emphasizing the required binding enforcement.
    input: Dictionary output from retrieve_policy.
    output: A single summarized string preserving the integrity of obligations.
    error_handling: Fallback to verbatim quotation if summary logic dictates any loss of semantic integrity.
