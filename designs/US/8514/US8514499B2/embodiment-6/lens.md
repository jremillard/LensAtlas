# Miniature camera lens, 6 elements, 5.51 mm, f/2.45

- lens: US8514499B2/embodiment-6
- source: US8514499B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.51
- f_number: 2.45
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.51 mm at f/2.45, with a
half field of 34.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.295 | air | stop |
| 2 | 2.115097 | 0.744 | 1.535 / 56.3 | element 1, asphere |
| 3 | -60.890881 | 0.11 | air | asphere |
| 4 | -66.519328 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.826338 | 0.739 | air | asphere |
| 6 | 100.813363 | 0.625 | 1.543 / 56.5 | element 3, asphere |
| 7 | 64.3915 | 0.528 | air | asphere |
| 8 | -1.339418 | 0.28 | 1.607 / 26.6 | element 4, asphere |
| 9 | -1.900346 | 0.05 | air | asphere |
| 10 | 5.7637 | 0.75 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.911648 | 0.359 | air | asphere |
| 12 | -11.081024 | 0.58 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.838177 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.197811 | -6.98272E-04 | -8.55217E-03 | 1.21652E-02 | -1.65263E-02 | 9.88918E-03 | -3.42223E-03 |
| 3 | -1 | -4.66339E-02 | 4.43957E-02 | -1.34393E-02 | -2.59747E-02 | 2.31452E-02 | -6.74126E-03 |
| 4 | 50 | -9.1319E-02 | 1.35677E-01 | -7.48983E-02 | -2.30708E-03 | 2.36024E-02 | -7.32693E-03 |
| 5 | -48.1644 | -3.2605E-02 | 8.45741E-02 | -5.30331E-02 | 1.42887E-02 | 3.63139E-03 | -1.06009E-03 |
| 6 | -1 | -8.24418E-02 | -3.25886E-03 | -1.07281E-03 | 4.92893E-03 | -5.80182E-03 | 1.923E-03 |
| 7 | -1 | -4.69286E-02 | -1.11284E-02 | 1.87339E-03 | 9.08524E-04 | -4.31597E-04 | -1.07888E-05 |
| 8 | -1.78865 | 1.57954E-01 | -1.84976E-01 | 1.21933E-01 | -5.87519E-02 | 1.66906E-02 | -2.03427E-03 |
| 9 | -0.495775 | 7.50053E-02 | -5.78709E-02 | 3.3275E-02 | -1.516E-02 | 3.8379E-03 | -3.39874E-04 |
| 10 | -8.14364 | -8.17911E-02 | 4.16204E-02 | -1.41084E-02 | 2.04977E-03 | -1.37787E-04 | 2.56969E-06 |
| 11 | -7.94914 | -2.92034E-02 | 4.10224E-03 | 6.31461E-03 | -3.306E-03 | 5.96212E-04 | -3.81295E-05 |
| 12 | -2.38632 | -4.16688E-02 | 9.27473E-03 | -7.15165E-04 | 1.17871E-06 | 3.07797E-06 | -1.53202E-07 |
| 13 | -8.7979 | -3.01336E-02 | 5.89269E-03 | -8.96223E-04 | 7.78846E-05 | -3.54179E-06 | 6.30234E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.51 | mm | 0.022 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
