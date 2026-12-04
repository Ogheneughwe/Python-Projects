# Friday presentation — slide outline (about 10 minutes)

Ogheneughwe Godwin AKISE · AMDOR Analytics Intermediate DS Internship · Week 1

| # | Slide title (the message) | Chart (outputs/figures/) | Point to make |
|---|---|---|---|
| 1 | Inspecting the top 3.5% of records catches 85% of failures | — | Name, programme, the answer in one line |
| 2 | The plant wants to know which machines to check first | — | Problem, prediction task, out of scope |
| 3 | 10,000 records, 3.4% failures, four expected fields missing | 01_class_balance_and_modes.png | Imbalance; no machine ID, time, vibration, maintenance; label noise |
| 4 | Failures sit at the extremes of load | 03_torque_vs_speed.png, 02_sensor_distributions.png | Torque, tool wear, speed; associations not causes |
| 5 | Leakage removed, three physical features added | 06_engineered_features.png | Mode flags excluded with an assert; temp diff, power, strain; no rolling features and why |
| 6 | Accuracy would fool us; PR-AUC picks the model | 07_cv_model_comparison.png | Dummy 96.6% accuracy, zero failures caught; RF 0.890 on CV |
| 7 | The final model catches 58 of 68 failures with 11 false alarms | 09_confusion_matrices.png | Test used once; cost 111 vs 459 baseline vs 680 nothing |
| 8 | Tool-wear failures are the blind spot | 08_threshold_tradeoff.png + recall_by_failure_mode.csv | HDF/PWF/OSF all caught; TWF 2 of 10; threshold 0.49 |
| 9 | Load, speed, temperature and tool wear drive the scores | 11_permutation_importance.png | Associations, not proof of cause |
| 10 | Use it as a daily inspection list, not an autopilot | 13_capacity_curve.png | Capacity choice; tool-life rule; better data; limitations |
