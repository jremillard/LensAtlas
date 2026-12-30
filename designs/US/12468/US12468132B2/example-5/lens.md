# Zoom lens, 18 elements, 28.53 to 192.46 mm, f/3.5 to 5.75

- lens: US12468132B2/example-5
- source: US12468132B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.53 to 192.46
- f_number: 3.5 to 5.75
- half_field_deg: 39 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 18
elements and 8 aspheric surfaces. The focal length is 28.53 to 192.46 mm at f/3.5 to 5.75, with a
half field of 39 to 6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.53 | 3.5 | 39 | 0.994 | 19.2782 | 5.5083 | 17.3235 |
| 2 | 74.3 | 4.09 | 16 | 26.9753 | 8.4771 | 2.2657 | 43.3374 |
| 3 | 192.46 | 5.75 | 6.3 | 54.4024 | 1.4872 | 0.9998 | 73.2919 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.8544 | 1.4084 | 1.84666 / 23.78 | element 1 |
| 2 | 78.7720 | 4.0098 | 1.52841 / 76.45 | element 2 |
| 3 | 1178.9254 | 0.0999 | air |  |
| 4 | 69.8826 | 3.5357 | 1.52841 / 76.45 | element 3 |
| 5 | 274.9872 | d5 | air |  |
| 6 | -79.1876 | 1.3146 | 1.85400 / 40.38 | element 4, asphere |
| 7 | 44.8021 | 5.6689 | air | asphere |
| 8 | -41.0337 | 1.0886 | 1.66304 / 60.84 | element 5 |
| 9 | 27.8964 | 4.2081 | 1.84666 / 23.78 | element 6 |
| 10 | -73.6110 | 4.7367 | air |  |
| 11 | -20.8709 | 0.8672 | 1.76352 / 54.06 | element 7 |
| 12 | -44.9746 | d12 | air |  |
| 13 | infinity | 1.5001 | air | stop |
| 14 | 31.3766 | 3.5544 | 1.77533 / 33.14 | element 8, asphere |
| 15 | 439.3222 | 0.418 | air | asphere |
| 16 | 27.7954 | 3.2273 | 1.55032 / 75.50 | element 9 |
| 17 | 85.6611 | 1.0081 | air |  |
| 18 | 32.7718 | 0.8482 | 1.97387 / 26.95 | element 10 |
| 19 | 15.2287 | 5.9718 | 1.48999 / 57.95 | element 11 |
| 20 | 4836.1549 | 1.4183 | air |  |
| 21 | -43.3262 | 0.8631 | 1.83806 / 23.79 | element 12 |
| 22 | 91.5792 | d22 | air |  |
| 23 | 33.9611 | 6.2775 | 1.49700 / 81.54 | element 13 |
| 24 | -31.5544 | 0.8444 | 1.96003 / 33.45 | element 14 |
| 25 | -94.7461 | 0.0998 | air |  |
| 26 | 51.2884 | 6.3571 | 1.78124 / 36.32 | element 15, asphere |
| 27 | -33.1512 | 2.4529 | air | asphere |
| 28 | 58.2270 | 3.5591 | 1.97735 / 21.70 | element 16 |
| 29 | -108.9392 | 0.8509 | 1.91163 / 38.53 | element 17 |
| 30 | 20.9832 | 15.6002 | air |  |
| 31 | -49.8976 | 3.1649 | 1.51001 / 63.47 | element 18, asphere |
| 32 | -131.3096 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.458935E-04 | -2.451351E-06 | -3.6922105E-06 | 4.3236972E-08 | 6.246088E-08 | -5.7534252E-09 | 1.846087E-10 | -2.3491868E-11 | 3.523218E-12 | -1.5499269E-13 | -3.7225619E-15 | 4.574289E-16 | -9.5025188E-18 |
| 7 | 0 | 2.4350307E-04 | 3.6544495E-06 | -5.3938036E-06 | 3.9191979E-07 | 1.1357783E-08 | -7.8583864E-10 | -2.0813309E-10 | 2.0778393E-11 | -4.726139E-13 | -1.7869498E-13 | 3.35801E-14 | -2.3269081E-15 | 5.7012314E-17 |
| 14 | 0 | 5.5712322E-07 | 8.0335468E-08 | 1.9158322E-07 | -2.7010346E-08 | -2.7244082E-09 | 4.7842471E-10 | 4.8790774E-11 | -9.2415441E-12 | 3.2659693E-14 | 4.4929083E-14 | -8.2525714E-16 | -1.2331717E-16 | 4.4807943E-18 |
| 15 | 0 | 6.4337565E-06 | -1.0842651E-06 | 3.305938E-07 | -6.451778E-08 | 3.2875282E-08 | -1.3371233E-08 | 2.9755526E-09 | -3.9657778E-10 | 3.3764626E-11 | -1.8857632E-12 | 6.8494956E-14 | -1.5123928E-15 | 1.5886399E-17 |
| 26 | 0 | -1.9490732E-05 | -3.5575686E-07 | 2.9061581E-07 | -5.357239E-08 | 3.3482667E-09 | -1.6486957E-11 | 2.8507031E-11 | -7.7225782E-12 | 5.6556435E-13 | 9.3127657E-15 | -3.6596332E-15 | 2.0422965E-16 | -3.9317101E-18 |
| 27 | 0 | 8.8404673E-06 | -1.0526549E-06 | 1.9036179E-07 | -9.7785111E-09 | -1.0469664E-09 | 1.0152556E-11 | 1.9256934E-11 | -1.3094559E-12 | -1.7416538E-14 | 3.7829161E-15 | -2.0679251E-16 | 1.5366434E-17 | -5.2727592E-19 |
| 31 | 0 | -3.6889097E-05 | -6.0497515E-06 | 1.1463129E-06 | -7.6210504E-08 | -3.0371168E-09 | 9.5225976E-10 | -1.6723948E-10 | 1.4828393E-11 | 1.1936109E-12 | -3.3874214E-13 | 2.4596591E-14 | -6.9688623E-16 | 5.0456996E-18 |
| 32 | 0 | -4.5124313E-05 | -3.7222445E-06 | 8.5350455E-07 | -5.2729281E-08 | -5.5039115E-09 | 8.1518507E-10 | -1.0106683E-11 | -2.3121063E-12 | 7.361427E-14 | -6.3349472E-15 | 1.0356282E-15 | -4.9353887E-17 | 6.6359189E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.53 | mm | 0.114 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.3235 | mm | 0.0143 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 74.3 | mm | 0.297 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.3374 | mm | 0.0372 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 192.46 | mm | 0.77 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.2919 | mm | 0.0962 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- The printed angle is the full field; half of it is given here.
