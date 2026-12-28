# Miniature camera lens, 6 elements, 3.802 mm, f/2.1

- lens: US10409038B2/embodiment-1
- source: US10409038B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.802
- f_number: 2.1
- half_field_deg: 38.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.802 mm at f/2.1, with a half field of
38.22 degrees.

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
- Half field: 38.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.156 | 0.24 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.592 | 0.048 | air | 2 in the patent, asphere |
| 4 | 1.633 | 0.608 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -14.884 | 0.623 | air | 4 in the patent, asphere |
| 6 | -11.171 | 0.438 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 9.972 | 0.235 | air | 6 in the patent, asphere |
| 8 | -2.435 | 0.386 | 1.713 / 53.94 | 7 in the patent, element 4, asphere |
| 9 | -1.824 | 0.03 | air | 8 in the patent, asphere |
| 10 | 6.797 | 0.743 | 1.713 / 53.94 | 9 in the patent, element 5, asphere |
| 11 | -6.273 | 0.618 | air | 10 in the patent, asphere |
| 12 | -1.621 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 10.263 | 0.13 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.0451 | 1.3624E-03 | -3.5739E-02 | -3.6237E-02 | 4.5063E-02 | 2.9978E-02 | -9.2293E-02 | 4.9735E-02 |
| 3 | -4.4199 | 4.9974E-03 | -3.1384E-02 | -7.1046E-02 | 9.6317E-02 | -4.5132E-02 | -1.1922E-02 | 1.7783E-02 |
| 4 | -3.3243 | 5.7666E-02 | 1.2143E-02 | -3.4946E-02 | 3.3441E-02 | -3.7449E-03 | -3.4561E-03 | -1.495E-03 |
| 5 | 0 | -2.6558E-02 | 7.6921E-03 | 3.3098E-02 | -3.6483E-02 | 3.0563E-02 | -2.1347E-02 | 2.5846E-03 |
| 6 | 0 | -1.611E-01 | 1.4013E-02 | 4.3207E-02 | -8.021E-02 | 1.1271E-02 | 6.9792E-02 | -4.7489E-02 |
| 7 | 0 | -1.3523E-01 | 4.5261E-02 | -1.2304E-02 | 4.1622E-03 | 3.0341E-03 | -1.1875E-03 | 3.8397E-04 |
| 8 | 1.8301 | 4.5832E-02 | -1.2082E-02 | 1.7788E-02 | 1.4492E-03 | -1.7202E-03 | -1.3466E-04 | 4.6049E-04 |
| 9 | -3.6485 | -4.1685E-02 | 1.1978E-02 | 7.0669E-03 | -9.9246E-04 | -1.5655E-04 | 2.1685E-04 | -8.316E-05 |
| 10 | 0 | -2.7E-02 | 4.0722E-04 | 2.9917E-04 | -4.8653E-05 | -1.3341E-05 | 2.0929E-06 | -2.7124E-06 |
| 11 | 0 | -3.4491E-03 | 2.2081E-03 | 4.6486E-04 | -7.7272E-05 | -3.3709E-05 | -1.4668E-06 | 1.098E-06 |
| 12 | -2.6545 | -2.5279E-02 | 6.4972E-03 | 5.774E-04 | -1.0416E-04 | -1.4317E-05 | -1.0555E-06 | 5.915E-07 |
| 13 | 4.6295 | -1.7782E-02 | 1.1184E-03 | -3.4111E-05 | -7.1311E-06 | -3.2233E-06 | 1.438E-08 | 5.1611E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.802 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.22 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
