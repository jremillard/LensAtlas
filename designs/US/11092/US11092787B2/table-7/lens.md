# Miniature camera lens, 8 elements, 1.02 mm, f/2.08

- lens: US11092787B2/table-7
- source: US11092787B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.02
- f_number: 2.08
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus having the same". It has 8 elements and 12 aspheric surfaces. The focal length
is 1.02 mm at f/2.08, with a half field of 97.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.08 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.000 | 2.25 | 1.51680 / 64.2 | element 1 |
| 2 | 15.000 | 2.25 | air |  |
| 3 | 12.185 | 1 | 1.77250 / 49.6 | element 2 |
| 4 | 2.896 | 1.92 | air |  |
| 5 | -97.558 | 1 | 1.54410 / 56.1 | element 3, asphere |
| 6 | 1.877 | 1.33 | air | asphere |
| 7 | 4.258 | 1.32 | 1.82943 / 37.0 | element 4, asphere |
| 8 | -5.483 | 0.62 | air | asphere |
| 9 | infinity | 0.05 | air | stop |
| 10 | 3.193 | 0.79 | 1.54410 / 56.1 | element 5, asphere |
| 11 | -1.540 | 0.05 | air | asphere |
| 12 | -1.554 | 0.4 | 1.65100 / 21.5 | element 6, asphere |
| 13 | 10.213 | 0.05 | air | asphere |
| 14 | 2.983 | 0.79 | 1.54410 / 56.1 | element 7, asphere |
| 15 | -3.111 | 0.05 | air | asphere |
| 16 | 1.498 | 0.41 | 1.65100 / 21.5 | element 8, asphere |
| 17 | 1.151 | 0.62 | air | asphere |
| 18 | infinity | 0.11 | 1.51680 / 64.2 | filter or cover glass |
| 19 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | -5.960784 | 1.249599E-02 | -5.952794E-03 | 1.086199E-03 | -1.221866E-04 | 7.985729E-06 | -2.14679E-07 | 0 |
| 6 | -1.035341 | 1.308319E-02 | -3.133746E-03 | -1.020466E-02 | 5.187253E-03 | -1.06515E-03 | 8.692665E-05 | 0 |
| 7 | -4.367624 | -2.293821E-03 | -1.655341E-03 | 8.465282E-04 | -1.513399E-04 | 9.05609E-06 | 0 | 0 |
| 8 | -4.055733 | 5.462141E-03 | 7.20322E-04 | -7.252394E-04 | -3.271813E-05 | 0 | 0 | 0 |
| 10 | -6.123601 | -1.461753E-02 | -3.222554E-01 | 8.933616E-01 | -2.103439E+00 | 0 | 0 | 0 |
| 11 | 1.832059 | -3.741947E-01 | 8.028174E-01 | -1.466917E+00 | 1.323842E+00 | -4.837835E-01 | 0 | 0 |
| 12 | -1.046872 | -2.109846E-01 | 7.776746E-01 | -1.679265E+00 | 1.26192E+00 | 0 | 0 | 0 |
| 13 | 98.546743 | 4.634829E-02 | 2.205788E-01 | -4.205415E-01 | 3.212317E-01 | -1.034005E-01 | 0 | 0 |
| 14 | -9.931645 | 1.187069E-02 | -6.440328E-02 | 8.357E-02 | -2.907811E-02 | 3.051794E-03 | 0 | 0 |
| 15 | -49.997029 | -2.949338E-01 | 4.122908E-01 | -5.110362E-01 | 3.681136E-01 | -1.096749E-01 | 1.052823E-02 | 0 |
| 16 | -6.899504 | -2.300065E-01 | -5.936136E-03 | 5.990223E-02 | -7.2797E-02 | 8.372566E-02 | -4.170945E-02 | 6.282552E-03 |
| 17 | -1.636345 | -3.409811E-01 | 1.801833E-01 | -5.984591E-02 | 5.159937E-03 | 5.985694E-03 | -2.782619E-03 | 3.498085E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.02 | mm | 0.01 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
