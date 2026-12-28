# Miniature camera lens, 6 elements, 3.778 mm, f/2.15

- lens: US10598897B2/embodiment-2
- source: US10598897B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.778
- f_number: 2.15
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.778 mm at f/2.15, with a half field of
38.2 degrees.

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
- Half field: 38.205 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.344 | 0.23 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.45 | 0.056 | air | 2 in the patent, asphere |
| 4 | 1.046 | 0.3 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | 1.998 | 0.246 | air | 4 in the patent, asphere |
| 6 | 2.822 | 0.23 | 1.8467 / 23.78 | 5 in the patent, element 3, asphere |
| 7 | 1.798 | 0.113 | air | 6 in the patent, asphere |
| 8 | 7.434 | 0.699 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.802 | 0.896 | air | 8 in the patent, asphere |
| 10 | -1.614 | 0.405 | 1.6397 / 23.53 | 9 in the patent, element 5, asphere |
| 11 | -2.547 | 0.067 | air | 10 in the patent, asphere |
| 12 | 1.692 | 0.758 | 1.8475 / 43.03 | 11 in the patent, element 6, asphere |
| 13 | 1.302 | 0.491 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3585 | -3.6496E-02 | 9.9116E-02 | -2.9886E-04 | 4.4492E-02 | -2E-01 | 2.7459E-01 | -8.1182E-02 |
| 3 | -7.4781 | -2.3439E-01 | 2.6481E-01 | 1.7482E-01 | -3.5437E-01 | 5.8817E-02 | 1.3969E-01 | 1.0999E-01 |
| 4 | 0 | -4.2202E-01 | 1.9873E-01 | -1.4676E-01 | -1.5414E-01 | 4.5386E-02 | 1.3224E-01 | -1.3093E-01 |
| 5 | 1.6217 | 7.4597E-02 | -2.8409E-01 | 1.0764E-01 | -5.3377E-03 | -4.0855E-02 | -4.4787E-02 | 1.7269E-02 |
| 6 | -5.3036 | -2.6092E-01 | 1.1172E-01 | -1.588E-02 | -4.4956E-03 | 6.0151E-03 | 3.7004E-03 | -2.14E-03 |
| 7 | -1.2584 | -3.0383E-01 | 1.8295E-01 | -6.1603E-02 | 6.4669E-03 | 1.1829E-03 | 5.9466E-03 | -3.8928E-04 |
| 8 | -2.4487 | -3.8034E-02 | -3.3699E-02 | 4.9311E-02 | -9.4593E-03 | -3.6547E-03 | 4.2114E-03 | -8.649E-04 |
| 9 | -0.35977 | -2.1393E-02 | -1.7448E-02 | 1.8538E-02 | -4.2536E-03 | -2.364E-03 | 2.4571E-03 | 2.0194E-03 |
| 10 | -17.432 | -4.2795E-02 | 9.3191E-03 | 1.452E-03 | -5.5494E-04 | 2.2341E-04 | -7.139E-07 | -2.0086E-06 |
| 11 | 0 | 1.675E-02 | 3.7677E-03 | 3.2505E-04 | 3.9828E-04 | 3.7326E-05 | -8.5723E-07 | -4.4483E-07 |
| 12 | -11.87 | -1.0328E-01 | 1.9633E-02 | -1.9627E-03 | 4.2501E-05 | -4.6427E-05 | 3.8328E-06 | 4.5359E-06 |
| 13 | -5.8552 | -5.9705E-02 | 1.4395E-02 | -2.3439E-03 | 1.0735E-04 | 1.8506E-05 | -2.4677E-06 | 6.1553E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.778 | mm | 0.0151 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.205 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
