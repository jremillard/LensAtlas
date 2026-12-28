# Miniature camera lens, 6 elements, 4.43 mm, f/2.09

- lens: US9817214B2/embodiment-4
- source: US9817214B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.43
- f_number: 2.09
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lenses and
photographing apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 4.43 mm at
f/2.09, with a half field of 36 degrees.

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
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 2.132 | 0.403 | 1.544 / 56 | element 1, asphere |
| 3 | 3.237 | 0.061 | air | asphere |
| 4 | 2.748 | 0.501 | 1.544 / 56 | element 2, asphere |
| 5 | -9.557 | 0.05 | air | asphere |
| 6 | 7.282 | 0.276 | 1.651 / 22 | element 3, asphere |
| 7 | 2.452 | 0.342 | air | asphere |
| 8 | -9.725 | 0.459 | 1.544 / 56 | element 4, asphere |
| 9 | -5.672 | 0.623 | air | asphere |
| 10 | -136.311 | 0.793 | 1.651 / 22 | element 5, asphere |
| 11 | 62.712 | 0.054 | air | asphere |
| 12 | 1.863 | 0.6 | 1.535 / 56 | element 6, asphere |
| 13 | 1.302 | 0.307 | air | asphere |
| 14 | infinity | 0.11 | 1.514 / 55 |  |
| 15 | infinity | 0.712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7561 | -2.5965E-02 | 7.6214E-03 | -8.6332E-02 | 1.2652E-01 | -1.246E-01 | 7.4868E-02 | -1.8808E-02 |
| 3 | -11.966 | -1.0601E-01 | 4.1048E-02 | -8.6272E-02 | 2.73E-01 | -3.7234E-01 | 2.4507E-01 | -6.45E-02 |
| 4 | -2.2897 | -8.6416E-02 | 9.5445E-02 | -1.4882E-01 | 4.3732E-01 | -6.1418E-01 | 4.1366E-01 | -1.1269E-01 |
| 5 | -200 | -1.07E-01 | 4.0574E-01 | -9.4855E-01 | 1.3446E+00 | -1.2325E+00 | 6.7555E-01 | -1.6693E-01 |
| 6 | 47.412 | -1.5224E-01 | 4.9337E-01 | -1.1061E+00 | 1.5501E+00 | -1.4563E+00 | 8.5575E-01 | -2.3765E-01 |
| 7 | -14.954 | 3.3942E-02 | 8.1864E-02 | -1.0584E-01 | 3.5465E-02 | 7.6756E-02 | -7.5862E-02 | 2.5827E-02 |
| 8 | 75.455 | -8.1911E-02 | -2.4879E-02 | 1.5406E-01 | -2.1252E-01 | 1.5626E-01 | -4.0016E-02 | -1.9868E-03 |
| 9 | 19.199 | -6.2204E-02 | -3.873E-02 | 1.183E-01 | -1.2009E-01 | 8.4275E-02 | -3.0834E-02 | 5.0677E-03 |
| 10 | -200 | 2.6601E-02 | -1.014E-01 | 6.144E-02 | -2.3132E-02 | 4.7681E-03 | -4.6534E-04 | 1.415E-05 |
| 11 | 200 | -3.5366E-04 | -2.1499E-02 | 1.7984E-03 | 2.3989E-03 | -1.0505E-03 | 1.9187E-04 | -1.3739E-05 |
| 12 | -7.0358 | -1.5721E-01 | 7.0629E-02 | -2.8309E-02 | 7.7617E-03 | -1.2033E-03 | 9.6151E-05 | -3.16E-06 |
| 13 | -5.0544 | -8.008E-02 | 2.9463E-02 | -8.4303E-03 | 1.6734E-03 | -2.1695E-04 | 1.5979E-05 | -4.9541E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43 | mm | 0.0177 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  focal length.
