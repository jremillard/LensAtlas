# Miniature camera lens, 6 elements, 3.2 mm, f/2.15

- lens: US8687292B2/embodiment-9
- source: US8687292B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: 2.15
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image system lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.2 mm at f/2.15, with a half field
of 40.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.015 | 0.25 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.652 | 0.189 | air | asphere |
| 3 | infinity | -0.13 | air | stop |
| 4 | 1.654 | 0.44 | 1.542 / 62.9 | element 2, asphere |
| 5 | infinity | 0.287 | air | asphere |
| 6 | -14.818 | 0.391 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.322 | 0.285 | air | asphere |
| 8 | -0.905 | 0.279 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.79 | 0.03 | air | asphere |
| 10 | 2.157 | 0.5 | 1.535 / 56.3 | element 5, asphere |
| 11 | -59.694 | 0.216 | air | asphere |
| 12 | 1.62 | 0.754 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.177 | 0.45 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.408 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.52664 | -1.1422E-01 | 2.5456E-01 | -5.2149E-01 | 4.1126E-01 | -1.5035E-01 | 0 | 0 |
| 2 | -5.9283 | -1.1773E-01 | 8.7307E-01 | -1.8891E+00 | 1.8307E+00 | -6.795E-01 | 0 | 0 |
| 4 | -3.553 | -1.5036E-01 | 8.3271E-01 | -1.7372E+00 | 1.8507E+00 | -7.0115E-01 | 0 | 0 |
| 5 | 0 | -1.5013E-01 | -3.9042E-02 | 2.1926E-01 | -2.7683E-01 | -1.8952E-01 | 6.5005E-01 | 0 |
| 6 | 0 | -2.6119E-01 | -4.5031E-02 | -9.7777E-02 | 1.6233E-01 | 2.2136E-01 | -1.7167E-01 | 0 |
| 7 | -19.743 | -2.8064E-01 | -6.4552E-02 | -3.1606E-02 | 2.5031E-01 | -9.5452E-02 | -3.2762E-02 | 0 |
| 8 | -2.6923 | -3.7062E-01 | 9.2214E-02 | 4.8736E-01 | -6.9313E-01 | 5.3321E-01 | -1.659E-01 | 0 |
| 9 | 0.40053 | -2.8757E-01 | 3.005E-01 | 1.8422E-03 | -1.1638E-01 | 5.3399E-02 | 8.093E-03 | 0 |
| 10 | -16.497 | 7.7593E-02 | -1.509E-01 | 8.88E-02 | -3.2254E-02 | -8.6395E-04 | 2.0994E-03 | 0 |
| 11 | -20 | 2.3871E-01 | -3.6866E-01 | 3.0707E-01 | -1.7296E-01 | 6.0413E-02 | -1.1504E-02 | 8.9606E-04 |
| 12 | -5.008 | -2.0185E-01 | 3.109E-02 | 1.8593E-02 | -9.9549E-03 | 2.2881E-03 | -2.3623E-04 | -7.123E-06 |
| 13 | -2.866 | -1.7479E-01 | 9.7308E-02 | -4.2893E-02 | 1.2945E-02 | -2.4451E-03 | 2.5696E-04 | -1.1525E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
