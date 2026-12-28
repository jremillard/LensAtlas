# Miniature camera lens, 6 elements, 3.638 mm, f/2.04

- lens: US11378777B2/embodiment-1
- source: US11378777B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.638
- f_number: 2.04
- half_field_deg: 41.52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.638 mm at f/2.04, with a half field
of 41.52 degrees.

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
- Half field: 41.525 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 5.817 | 0.268 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 21.123 | 0.027 | air | 2 in the patent, asphere |
| 4 | 1.801 | 0.25 | 1.651 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 1.676 | 0.09 | air | 4 in the patent, asphere |
| 6 | 4.177 | 0.25 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.535 | 0.054 | air | 6 in the patent, asphere |
| 8 | 3.384 | 0.58 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -6.145 | 0.95 | air | 8 in the patent, asphere |
| 10 | -8.972 | 0.592 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.161 | 0.374 | air | 10 in the patent, asphere |
| 12 | -7.507 | 0.429 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.346 | 0.909 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.5369E-02 | 1.484E-01 | -2.7331E-01 | -6.0509E-01 | 2.8454E+00 | -3.5449E+00 | 1.5092E+00 |
| 3 | 0 | 9.1462E-02 | -5.7479E-02 | -2.5044E-01 | 1.7992E+00 | -3.8939E+00 | 3.7661E+00 | -1.3637E+00 |
| 4 | -0.064481 | -1.386E-01 | -8.5614E-02 | 7.4193E-02 | -6.1191E-02 | -9.5849E-02 | 1.5053E-01 | -1.0578E-01 |
| 5 | -0.012658 | -1.232E-01 | -3.3249E-02 | -3.2026E-02 | 1.9728E-02 | -4.0303E-03 | -9.1683E-03 | -2.54E-03 |
| 6 | -0.86026 | 8.1455E-03 | -3.8714E-03 | 1.3259E-02 | -1.2033E-03 | -5.0453E-03 | -1.4146E-03 | -8.511E-04 |
| 7 | -0.0050601 | -3.2827E-02 | 1.0514E-02 | -8.3891E-04 | 1.961E-03 | 2.3076E-03 | -1.0717E-03 | -2.3399E-03 |
| 8 | 0 | -5.1802E-03 | 6.0032E-03 | 2.3083E-03 | 3.4377E-03 | 8.5416E-04 | -2.3256E-03 | 7.7128E-04 |
| 9 | 0 | -2.1151E-02 | -4.905E-03 | -5.8755E-03 | 5.5475E-03 | 2.1402E-03 | 1.9017E-03 | 1.6961E-04 |
| 10 | 0 | -3.3016E-02 | 4.7499E-03 | 1.2026E-03 | -8.0514E-04 | -3.675E-04 | -2.657E-05 | 6.3537E-06 |
| 11 | -3.6441 | -4.3416E-02 | 1.7843E-02 | 1.4681E-03 | -2.2173E-04 | -5.9177E-05 | -7.2324E-06 | -1.5977E-06 |
| 12 | 0 | -9.2335E-03 | -1.5072E-03 | 1.1892E-03 | -2.0199E-05 | -1.6786E-05 | -2.0187E-06 | 3.7863E-07 |
| 13 | -6.857 | -2.4497E-02 | 3.6319E-03 | -3.4035E-04 | 3.735E-07 | 2.2276E-06 | -6.1466E-08 | -9.0795E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.638 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.525 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
