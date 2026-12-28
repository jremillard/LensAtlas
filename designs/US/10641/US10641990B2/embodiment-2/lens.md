# Miniature camera lens, 6 elements, 3.805 mm, f/2.1

- lens: US10641990B2/embodiment-2
- source: US10641990B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.805
- f_number: 2.1
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.805 mm at f/2.1, with a half field of
38.23 degrees.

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
- Half field: 38.225 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.346 | 0.24 | 1.8052 / 25.46 | 1 in the patent, element 1, asphere |
| 3 | 1.643 | 0.047 | air | 2 in the patent, asphere |
| 4 | 1.575 | 0.634 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -8.157 | 0.613 | air | 4 in the patent, asphere |
| 6 | -36.218 | 0.319 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 5.734 | 0.307 | air | 6 in the patent, asphere |
| 8 | -2.429 | 0.473 | 1.7738 / 47.17 | 7 in the patent, element 4, asphere |
| 9 | -1.598 | 0.035 | air | 8 in the patent, asphere |
| 10 | 9.851 | 0.599 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -5.257 | 0.608 | air | 10 in the patent, asphere |
| 12 | -1.81 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 5.006 | 0.179 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.8939 | -3.0625E-03 | -4.156E-02 | -3.9797E-02 | 5.717E-02 | 3.1938E-02 | -1.043E-01 | 5.4547E-02 |
| 3 | -5.4731 | -7.4128E-03 | -3.3258E-02 | -6.3666E-02 | 9.944E-02 | -4.4363E-02 | -1.8493E-02 | 2.012E-02 |
| 4 | -3.9235 | 6.0134E-02 | 1.3752E-02 | -3.473E-02 | 3.9002E-02 | -8.0572E-03 | -7.6268E-03 | 2.7752E-03 |
| 5 | 0 | -2.7327E-02 | 1.2065E-02 | 3.4712E-02 | -3.6219E-02 | 2.5629E-02 | -2.3062E-02 | 7.2526E-03 |
| 6 | 0 | -2.2464E-01 | 1.9535E-02 | 4.3642E-02 | -7.9405E-02 | 8.2576E-03 | 6.4823E-02 | -4.1137E-02 |
| 7 | 0 | -1.7219E-01 | 4.9416E-02 | -1.284E-02 | 2.3887E-03 | 2.5662E-03 | -5.722E-04 | 1.2246E-03 |
| 8 | 2.0264 | 3.5129E-02 | -2.3768E-02 | 1.4309E-02 | 6.4218E-04 | -9.4246E-04 | 6.1963E-04 | 9.246E-04 |
| 9 | -2.9654 | -5.5705E-02 | 5.9529E-03 | 5.104E-03 | -1.3195E-03 | -8.2418E-05 | 2.9862E-04 | 2.8876E-05 |
| 10 | 0 | -1.8714E-02 | 4.7284E-03 | -7.1623E-04 | -4.0184E-04 | 6.0972E-06 | 1.7734E-05 | -6.5627E-06 |
| 11 | 0 | 1.4237E-03 | 3.0817E-03 | 3.8158E-04 | -1.7484E-04 | -5.1555E-05 | -1.5312E-06 | 2.1646E-06 |
| 12 | -4.6872 | -4.0032E-02 | 4.6643E-03 | 7.1269E-04 | -4.9719E-05 | -4.9759E-06 | -1.2394E-06 | 3.6929E-07 |
| 13 | 0.044414 | -3.3968E-02 | 2.8573E-03 | -6.4686E-06 | -2.4764E-05 | -3.3565E-06 | 1.0814E-07 | 4.8788E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.805 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.225 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
