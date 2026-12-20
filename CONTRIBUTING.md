# Contributing to the academic portal

Start with the grade calculator in `engine/gpa_engine.py`. From the repository root, run the following with Python 3.

```sh
python -m unittest -v test_grade_boundaries
```

This test file uses the standard library and synthetic marks. You can run it without starting the dashboard, logging in to the portal or configuring a messaging provider.

## Two bugs you can reproduce offline

Check open issues and pull requests before starting. Pick one case, write a failing test and keep your fix focused on that behaviour.

### Unknown target grades appear secured

Run `GPAEngine.calculate_marks_needed_in_final(21, 45, 30, "Z")` after importing `GPAEngine` from `engine.gpa_engine`. The result says the target is already secured because the lookup falls back to zero. Propose an explicit invalid-target response and cover both a real F grade and a lowercase valid grade. Check callers before changing the response format.

### Fractional exam totals get truncated in the advice

Run `GPAEngine.calculate_marks_needed_in_final(42, 60, 40.5, "B")`. Compare `final_exam_total` with the denominator in `status_message`. Show the actual total in the advice and keep whole numbers readable. Cover both cases in tests.

## Sending a patch

1. Fork the repository, create a topic branch and use invented example data.
2. Run the focused tests above. For changes outside the calculator, follow the setup and test instructions in the [README](README.md).
3. Open a pull request with the input, the old and new results, and the commands you ran. Mention anything you could not test.

Keep student records, portal screenshots, session cookies, phone numbers and local databases out of issues, commits and test fixtures.
