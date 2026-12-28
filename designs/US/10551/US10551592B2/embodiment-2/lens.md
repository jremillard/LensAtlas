# Miniature camera lens, 6 elements, 4.071 mm, f/2.2

- lens: US10551592B2/embodiment-2
- source: US10551592B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.071
- f_number: 2.2
- half_field_deg: 43.62
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.071 mm at f/2.2, with a half field of
43.62 degrees.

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
- Half field: 43.625 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 2.551 | 0.34 | 1.618 / 63.4 | 1 in the patent, element 1, asphere |
| 3 | 8.476 | 0.035 | air | 2 in the patent, asphere |
| 4 | 2.032 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.709 | 0.428 | air | 4 in the patent, asphere |
| 6 | -34.285 | 0.23 | 1.8081 / 22.76 | 5 in the patent, element 3, asphere |
| 7 | 9.312 | 0.05 | air | 6 in the patent, asphere |
| 8 | 6.537 | 0.695 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -5.153 | 0.694 | air | 8 in the patent, asphere |
| 10 | 11.138 | 0.559 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.438 | 0.835 | air | 10 in the patent, asphere |
| 12 | -1.66 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.652 | 0.145 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.50558 | 2.4792E-02 | -1.144E-02 | 2.5605E-02 | 7.957E-03 | -1.8003E-02 | 1.5269E-02 | 0 |
| 3 | -150 | 3.6743E-02 | -4.4194E-03 | 3.169E-02 | 2.1602E-02 | -1.9685E-02 | -4.0033E-02 | 4.5254E-02 |
| 4 | -0.41832 | -8.4292E-02 | 2.1338E-02 | 2.9663E-02 | -2.4356E-02 | -1.0929E-02 | 3.1849E-03 | 6.2903E-04 |
| 5 | 0 | -9.0264E-02 | -8.3145E-03 | 2.5529E-02 | -1.0308E-02 | -1.2536E-02 | -4.0896E-03 | 3.4551E-03 |
| 6 | 0 | -5.3321E-02 | -1.3244E-02 | -5.0609E-03 | -4.5103E-03 | -4.6862E-03 | 3.9503E-04 | 5.1694E-03 |
| 7 | 50.146 | -7.21E-02 | 1.8459E-02 | 4.6291E-03 | -1.3229E-02 | 5.7083E-03 | -6.6681E-04 | 0 |
| 8 | 2.152 | -7.703E-02 | 4.0318E-02 | -4.0442E-03 | -9.7838E-04 | 5.9369E-04 | -2.7656E-04 | 1.5575E-04 |
| 9 | -0.82304 | -6.1752E-02 | -5.9462E-03 | -3.7124E-04 | 1.9164E-03 | -1.2793E-03 | 7.7947E-05 | 4.3123E-04 |
| 10 | 32.018 | -3.4311E-02 | 5.8425E-03 | -3.89E-03 | 1.6916E-04 | 1.0539E-05 | 8.6825E-06 | -2.325E-06 |
| 11 | -0.42433 | 2.3918E-02 | 6.7432E-03 | -2.0717E-03 | 2.3381E-04 | -4.9145E-06 | -3.9871E-07 | -5.5149E-08 |
| 12 | -2.9499 | -3.1787E-02 | 7.261E-03 | 9.9391E-05 | -6.9815E-05 | -6.1146E-06 | 1.3753E-06 | -5.0136E-08 |
| 13 | 3.3781 | -2.741E-02 | 2.816E-03 | -2.2895E-04 | 6.6486E-06 | -4.7023E-06 | 8.1458E-07 | -4.1512E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.071 | mm | 0.0163 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.625 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
