# Miniature camera lens, 6 elements, 4.455 mm, f/2.2

- lens: US10409034B2/embodiment-1
- source: US10409034B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.455
- f_number: 2.2
- half_field_deg: 41.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.455 mm at f/2.2, with a half field of
41.19 degrees.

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
- Half field: 41.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.716 | 0.593 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 10.372 | 0.049 | air | 2 in the patent, asphere |
| 4 | 6.21 | 0.27 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 2.883 | 0.472 | air | 4 in the patent, asphere |
| 6 | -304.22 | 0.531 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -5.97 | 0.231 | air | 6 in the patent, asphere |
| 8 | -3.839 | 0.414 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -10.307 | 0.318 | air | 8 in the patent, asphere |
| 10 | 3.149 | 0.442 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | -74.922 | 0.889 | air | 10 in the patent, asphere |
| 12 | -1.435 | 0.289 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | -5.801 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30075 | 5.9954E-03 | 5.5409E-04 | -1.799E-02 | 3.9824E-03 | -4.0735E-03 | 6.7712E-03 | -1.0217E-02 |
| 3 | 44.11 | -1.2426E-01 | 1.1171E-01 | -3.7375E-02 | -4.1286E-02 | 4.0891E-03 | 7.3421E-03 | -1.4803E-03 |
| 4 | 24.396 | -1.4103E-01 | 1.8545E-01 | -6.4095E-02 | -3.2487E-02 | 4.2252E-03 | 1.2035E-02 | -7.9835E-04 |
| 5 | 4.9714 | -4.3984E-02 | 8.8527E-02 | -4.1879E-02 | 1.2597E-02 | -2.2458E-02 | 5.3557E-02 | -3.1391E-02 |
| 6 | 0 | -7.1876E-02 | -1.7455E-02 | -1.3451E-02 | -2.0782E-02 | 2.8572E-02 | -1.9837E-02 | 1.5487E-02 |
| 7 | -36.693 | -7.4896E-02 | -2.7383E-02 | 6.9682E-03 | 6.2247E-03 | -1.3247E-02 | 7.9894E-03 | -7.0454E-04 |
| 8 | -38.887 | -1.1461E-01 | 7.653E-02 | -1.5049E-02 | -4.5049E-04 | 2.2248E-03 | -1.2938E-03 | 1.7931E-04 |
| 9 | -11.724 | -1.176E-01 | 5.8453E-02 | -1.0572E-03 | -2.0697E-03 | -3.0839E-04 | 1.1337E-04 | -1.9806E-06 |
| 10 | -1.363 | -5.894E-02 | 1.1384E-03 | -3.0439E-04 | -9.2598E-04 | 5.9189E-04 | -1.92E-04 | 2.3091E-05 |
| 11 | 0 | 2.8802E-02 | -3.0707E-02 | 8.947E-03 | -1.6191E-03 | 1.7777E-04 | -1.4091E-05 | 8.6389E-07 |
| 12 | -1.5659 | 2.3536E-02 | -1.5562E-02 | 5.8205E-03 | -9.9131E-04 | 8.9466E-05 | -4.2384E-06 | 8.5825E-08 |
| 13 | -19.934 | 3.7995E-03 | -8.2481E-03 | 2.6978E-03 | -5.1284E-04 | 5.2828E-05 | -2.6883E-06 | 6.0296E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.455 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.19 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
