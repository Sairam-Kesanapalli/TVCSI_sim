# S8 analysis of `results\final_20261116`

Test seeds: 20. 95 % CI = Student t over seeds; paired tests over seeds, Holm-corrected.

## Default point

```
                scheme  n_seeds  utility  utility_ci95      bits  bits_ci95  regret  regret_ci95   cvar  cvar_ci95  violation_rate_feasible  violation_rate_feasible_ci95  crit_worst_violation_feasible  crit_worst_violation_feasible_ci95  reliability_met  reliability_met_ci95  objective_p1  objective_p1_ci95
       BestBeam_oracle       20   2.8506        0.0176       NaN        NaN  0.0000       0.0000 1.0275     0.0214                   0.0000                        0.0000                         0.0000                              0.0000             1.00                0.0000           NaN                NaN
                 Exact       20   2.8388        0.0176   20.5499     0.8022  0.2577       0.0051 1.0483     0.0205                   0.0114                        0.0014                         0.0143                              0.0016             1.00                0.0000        2.6874             0.0180
         full_feedback       20   2.8045        0.0176 1024.0000     0.0000  0.0576       0.0021 1.1253     0.0291                   0.0408                        0.0038                         0.0485                              0.0044             1.00                0.0000        1.5244             0.0194
              Proposed       20   2.7798        0.0192  255.9848     0.0092  0.1607       0.0047 1.1915     0.0354                   0.0561                        0.0066                         0.0677                              0.0074             1.00                0.0000        2.3244             0.0215
             Optimised       20   2.7794        0.0194  256.0000     0.0000  0.1617       0.0049 1.1931     0.0352                   0.0567                        0.0067                         0.0685                              0.0079             1.00                0.0000        2.3237             0.0218
         Proposed_risk       20   2.7780        0.0190  255.9882     0.0073  0.1664       0.0059 1.1994     0.0394                   0.0545                        0.0060                         0.0665                              0.0073             1.00                0.0000        2.3228             0.0213
Proposed_no_importance       20   2.7727        0.0201  255.9764     0.0086  0.1507       0.0051 1.2165     0.0372                   0.0558                        0.0065                         0.0691                              0.0080             1.00                0.0000        2.3095             0.0235
              Baseline       20   2.7324        0.0199  256.0000     0.0000  0.1252       0.0041 1.2894     0.0397                   0.1069                        0.0094                         0.1249                              0.0105             0.10                0.1441        2.2580             0.0230
       importance_only       20   2.6893        0.0193  256.0000     0.0000  0.2566       0.0069 1.3534     0.0362                   0.1963                        0.0130                         0.2158                              0.0118             0.00                0.0000        2.2525             0.0213
       fill_importance       20   2.6893        0.0193  256.0000     0.0000  0.2566       0.0069 1.3534     0.0362                   0.1963                        0.0130                         0.2158                              0.0118             0.00                0.0000        2.2525             0.0213
              fill_age       20   2.6809        0.0179  256.0000     0.0000  0.1736       0.0035 1.4301     0.0377                   0.1585                        0.0084                         0.1719                              0.0078             0.00                0.0000        2.2291             0.0196
         fill_periodic       20   2.6250        0.0179  256.0000     0.0000  0.2181       0.0045 1.5723     0.0516                   0.2099                        0.0120                         0.2248                              0.0111             0.00                0.0000        2.1638             0.0205
         snr_threshold       20   2.1042        0.0690  256.0000     0.0000  0.3928       0.0164 2.3514     0.0920                   0.4051                        0.0677                         0.5877                              0.1050             0.05                0.1047        1.5381             0.0783
      fill_uncertainty       20   1.9770        0.0837  256.0000     0.0000  0.4885       0.0245 2.5889     0.1364                   0.4639                        0.0745                         0.5830                              0.0899             0.00                0.0000        1.4246             0.0970
          fill_channel       20   1.8042        0.0900  256.0000     0.0000  0.5367       0.0209 2.8545     0.1216                   0.5968                        0.0768                         0.7034                              0.0686             0.00                0.0000        1.2265             0.1016
       prediction_only       20   1.2323        0.1255    0.0000     0.0000  0.7364       0.0363 3.4784     0.1592                   0.7483                        0.1011                         0.8932                              0.0978             0.00                0.0000        0.8845             0.1406
       Proposed_plugin       20   1.2323        0.1255    0.0000     0.0000  0.7364       0.0363 3.4784     0.1592                   0.7483                        0.1011                         0.8932                              0.0978             0.00                0.0000        0.8845             0.1406
      Optimised_plugin       20   1.2323        0.1255    0.0000     0.0000  0.7364       0.0363 3.4784     0.1592                   0.7483                        0.1011                         0.8932                              0.0978             0.00                0.0000        0.8845             0.1406
```

## Proposed - each simple baseline (default point)

```
     ref            other  n  mean_diff     ci95  wins   p  p_holm
Proposed    fill_periodic 20   0.154817 0.007950    20 0.0     0.0
Proposed         fill_age 20   0.098879 0.005718    20 0.0     0.0
Proposed  fill_importance 20   0.090548 0.005825    20 0.0     0.0
Proposed  prediction_only 20   1.547509 0.118636    20 0.0     0.0
Proposed     fill_channel 20   0.975607 0.084105    20 0.0     0.0
Proposed         Baseline 20   0.047450 0.004320    20 0.0     0.0
Proposed    snr_threshold 20   0.675574 0.065441    20 0.0     0.0
Proposed fill_uncertainty 20   0.802840 0.082892    20 0.0     0.0
```

## Proposed vs the best simple baseline at every sweep point

```
         sweep       x   best_baseline  proposed     best    diff   ci95  wins  n  p_holm  rel_pct  significant  all_simple_beaten
        budget   0.040        fill_age    2.5535   2.4420  0.1115 0.0089    20 20  0.0000   4.5638         True               True
        budget   0.050        fill_age    2.5535   2.4420  0.1115 0.0089    20 20  0.0000   4.5638         True               True
        budget   0.075        fill_age    2.6492   2.5590  0.0901 0.0093    20 20  0.0000   3.5225         True               True
        budget   0.100 fill_importance    2.6972   2.6041  0.0931 0.0076    20 20  0.0000   3.5738         True               True
        budget   0.125        Baseline    2.7335   2.6555  0.0780 0.0061    20 20  0.0000   2.9371         True               True
        budget   0.150        Baseline    2.7335   2.6555  0.0780 0.0061    20 20  0.0000   2.9371         True               True
        budget   0.200        Baseline    2.7633   2.6900  0.0733 0.0056    20 20  0.0000   2.7245         True               True
        budget   0.250        Baseline    2.7798   2.7324  0.0474 0.0043    20 20  0.0000   1.7366         True               True
        budget   0.300        Baseline    2.7817   2.7324  0.0493 0.0043    20 20  0.0000   1.8042         True               True
        budget   0.400        fill_age    2.7940   2.7465  0.0475 0.0038    20 20  0.0000   1.7294         True               True
        budget   0.500        Baseline    2.7996   2.7783  0.0213 0.0039    20 20  0.0000   0.7658         True               True
        budget   0.600 fill_importance    2.8010   2.7851  0.0159 0.0020    20 20  0.0000   0.5696         True               True
        budget   0.750 fill_importance    2.8033   2.7977  0.0056 0.0008    20 20  0.0000   0.2011         True               True
        budget   0.900 fill_importance    2.8037   2.8021  0.0016 0.0007    17 20  0.0001   0.0577         True               True
        budget   1.000        fill_age    2.8038   2.8045 -0.0006 0.0006     6 20  0.2583  -0.0225        False              False
         users   2.000        Baseline    0.8058   0.8025  0.0033 0.0010    18 20  0.0000   0.4110         True               True
         users   3.000 fill_importance    1.1417   1.1322  0.0094 0.0026    19 20  0.0000   0.8315         True               True
         users   4.000        Baseline    1.4787   1.4659  0.0129 0.0023    20 20  0.0000   0.8777         True               True
         users   5.000   fill_periodic    1.8077   1.7682  0.0394 0.0041    20 20  0.0000   2.2307         True               True
         users   6.000        Baseline    2.2172   2.1826  0.0346 0.0045    20 20  0.0000   1.5840         True               True
         users   8.000        Baseline    2.7798   2.7324  0.0474 0.0043    20 20  0.0000   1.7366         True               True
         users  10.000        Baseline    3.2678   3.2068  0.0610 0.0040    20 20  0.0000   1.9022         True               True
         users  12.000        Baseline    3.6275   3.5742  0.0534 0.0036    20 20  0.0000   1.4929         True               True
         users  14.000        Baseline    3.7998   3.7574  0.0423 0.0040    20 20  0.0000   1.1268         True               True
         users  16.000        Baseline    4.0972   4.0471  0.0501 0.0040    20 20  0.0000   1.2378         True               True
         speed   3.000        fill_age    2.8186   2.8084  0.0102 0.0028    20 20  0.0000   0.3635         True               True
         speed   5.000        fill_age    2.8199   2.8106  0.0092 0.0030    19 20  0.0000   0.3284         True               True
         speed  10.000        fill_age    2.8217   2.8061  0.0156 0.0032    20 20  0.0000   0.5571         True               True
         speed  15.000        fill_age    2.8106   2.7767  0.0339 0.0037    20 20  0.0000   1.2196         True               True
         speed  20.000        Baseline    2.7932   2.7564  0.0368 0.0051    20 20  0.0000   1.3341         True               True
         speed  30.000        Baseline    2.7798   2.7324  0.0474 0.0043    20 20  0.0000   1.7366         True               True
         speed  40.000        Baseline    2.7648   2.6964  0.0684 0.0057    20 20  0.0000   2.5381         True               True
         speed  50.000        Baseline    2.7527   2.6654  0.0873 0.0054    20 20  0.0000   3.2741         True               True
         speed  60.000        Baseline    2.7406   2.6325  0.1081 0.0067    20 20  0.0000   4.1048         True               True
         speed  70.000        Baseline    2.7383   2.6068  0.1315 0.0061    20 20  0.0000   5.0452         True               True
         speed  80.000        Baseline    2.7300   2.5844  0.1456 0.0053    20 20  0.0000   5.6343         True               True
         speed  90.000        Baseline    2.7275   2.5614  0.1661 0.0079    20 20  0.0000   6.4852         True               True
         speed 100.000        Baseline    2.7199   2.5395  0.1804 0.0085    20 20  0.0000   7.1033         True               True
critical_share   0.000        Baseline    2.7219   2.7051  0.0168 0.0026    20 20  0.0000   0.6228         True               True
critical_share   0.100        Baseline    2.7611   2.7270  0.0341 0.0043    20 20  0.0000   1.2505         True               True
critical_share   0.200        Baseline    2.7798   2.7324  0.0474 0.0043    20 20  0.0000   1.7366         True               True
critical_share   0.250        Baseline    2.7798   2.7324  0.0474 0.0043    20 20  0.0000   1.7366         True               True
critical_share   0.300        Baseline    2.7798   2.7324  0.0474 0.0043    20 20  0.0000   1.7366         True               True
critical_share   0.400        Baseline    2.8023   2.7453  0.0570 0.0052    20 20  0.0000   2.0748         True               True
critical_share   0.500        Baseline    2.8259   2.7608  0.0651 0.0044    20 20  0.0000   2.3598         True               True
critical_share   0.600        Baseline    2.8473   2.7759  0.0715 0.0046    20 20  0.0000   2.5746         True               True
critical_share   0.700        Baseline    2.8733   2.7945  0.0788 0.0047    20 20  0.0000   2.8197         True               True
critical_share   0.800        Baseline    2.8733   2.7945  0.0788 0.0047    20 20  0.0000   2.8197         True               True
critical_share   0.900        Baseline    2.8815   2.8015  0.0800 0.0041    20 20  0.0000   2.8573         True               True
critical_share   1.000        Baseline    2.9026   2.8215  0.0811 0.0048    20 20  0.0000   2.8745         True               True
           snr  -5.000 prediction_only    0.0400   0.0400  0.0000 0.0000     0 20  1.0000   0.0000        False              False
           snr  -2.500 prediction_only    0.1347   0.1130  0.0217 0.0224    12 20  0.0572  19.2217        False              False
           snr   0.000        fill_age    0.3388   0.3125  0.0264 0.0154    16 20  0.0020   8.4414         True               True
           snr   2.500        fill_age    0.7953   0.6689  0.1264 0.0096    20 20  0.0000  18.8987         True               True
           snr   5.000        fill_age    1.2938   1.1297  0.1641 0.0065    20 20  0.0000  14.5305         True               True
           snr   7.500        fill_age    1.7180   1.6089  0.1091 0.0089    20 20  0.0000   6.7818         True               True
           snr  10.000        Baseline    2.1222   2.0425  0.0796 0.0060    20 20  0.0000   3.8992         True               True
           snr  12.500        Baseline    2.4998   2.4499  0.0499 0.0042    20 20  0.0000   2.0360         True               True
           snr  15.000        Baseline    2.7798   2.7324  0.0474 0.0043    20 20  0.0000   1.7366         True               True
           snr  17.500        Baseline    2.9152   2.8791  0.0360 0.0039    20 20  0.0000   1.2519         True               True
           snr  20.000        Baseline    2.9660   2.9428  0.0232 0.0025    20 20  0.0000   0.7882         True               True
           snr  22.500        Baseline    2.9838   2.9709  0.0129 0.0020    20 20  0.0000   0.4341         True               True
           snr  25.000        Baseline    2.9899   2.9821  0.0078 0.0012    20 20  0.0000   0.2618         True               True
           snr  27.500        Baseline    2.9924   2.9863  0.0062 0.0015    20 20  0.0000   0.2073         True               True
           snr  30.000        Baseline    2.9931   2.9888  0.0043 0.0012    20 20  0.0000   0.1440         True               True
           snr  32.500        Baseline    2.9938   2.9905  0.0032 0.0012    16 20  0.0000   0.1087         True               True
           snr  35.000        fill_age    2.9941   2.9924  0.0017 0.0007    18 20  0.0001   0.0583         True               True
  users_scaled   8.000        Baseline    2.7798   2.7324  0.0474 0.0043    20 20  0.0000   1.7366         True               True
  users_scaled  16.000        Baseline    5.5621   5.4653  0.0967 0.0045    20 20  0.0000   1.7700         True               True
  users_scaled  32.000        Baseline   11.1227  10.9274  0.1952 0.0087    20 20  0.0000   1.7867         True               True
  users_scaled  64.000        Baseline   22.2288  21.8303  0.3986 0.0112    20 20  0.0000   1.8257         True               True
  users_scaled 128.000        Baseline   44.5185  43.7076  0.8109 0.0214    20 20  0.0000   1.8554         True               True
  users_scaled 256.000        Baseline   89.0066  87.3918  1.6148 0.0196    20 20  0.0000   1.8478         True               True
  users_scaled 500.000        Baseline  173.8630 170.7191  3.1440 0.0395    20 20  0.0000   1.8416         True               True
```

* budget: significant win at 14/15 points; gain -0.02 % .. +4.56 %
* users: significant win at 10/10 points; gain +0.41 % .. +2.23 %
* speed: significant win at 13/13 points; gain +0.33 % .. +7.10 %
* critical_share: significant win at 12/12 points; gain +0.62 % .. +2.87 %
* snr: significant win at 15/17 points; gain +0.00 % .. +19.22 %
* users_scaled: significant win at 7/7 points; gain +1.74 % .. +1.86 %
* ALL sweeps: significant win at 71/74 points
