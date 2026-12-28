# Miniature camera lens, 6 elements, 3.805 mm, f/2.1

- lens: US10353181B1/embodiment-1
- source: US10353181B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.805
- f_number: 2.1
- half_field_deg: 38.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.805 mm at f/2.1, with a half field of
38.17 degrees.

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
- Half field: 38.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.678 | 0.24 | 1.7174 / 29.5 | 1 in the patent, element 1, asphere |
| 3 | 1.945 | 0.047 | air | 2 in the patent, asphere |
| 4 | 1.772 | 0.62 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -8.598 | 0.654 | air | 4 in the patent, asphere |
| 6 | -5.391 | 0.483 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 15.138 | 0.174 | air | 6 in the patent, asphere |
| 8 | -2.49 | 0.525 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.552 | 0.03 | air | 8 in the patent, asphere |
| 10 | 4 | 0.77 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -3.287 | 0.529 | air | 10 in the patent, asphere |
| 12 | -1.818 | 0.25 | 1.713 / 53.94 | 11 in the patent, element 6, asphere |
| 13 | 5.554 | 0.164 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.8698 | -1.5486E-03 | -2.9994E-02 | -3.4203E-02 | 4.3151E-02 | 2.9088E-02 | -8.8856E-02 | 4.6556E-02 |
| 3 | -4.9188 | 8.9236E-03 | -2.7687E-02 | -7.1484E-02 | 1.0373E-01 | -3.7502E-02 | -2.2512E-02 | 1.7338E-02 |
| 4 | -2.7524 | 5.5065E-02 | -4.4873E-05 | -3.1165E-02 | 4.0508E-02 | -6.6219E-03 | -8.2856E-03 | 2.0847E-03 |
| 5 | -3.4727 | -3.0432E-02 | 4.1727E-04 | 2.8682E-02 | -3.65E-02 | 3.2442E-02 | -1.8928E-02 | 3.0733E-03 |
| 6 | 0 | -1.818E-01 | 5.4788E-03 | 4.246E-02 | -7.8282E-02 | 9.8914E-03 | 6.8416E-02 | -4.1643E-02 |
| 7 | 0 | -1.3961E-01 | 4.7302E-02 | -1.2792E-02 | 3.9915E-03 | 2.747E-03 | -1.3972E-03 | 3.2924E-04 |
| 8 | 1.8318 | 4.9528E-02 | -1.48E-02 | 1.8125E-02 | 1.3983E-03 | -1.796E-03 | -1.9587E-04 | 3.9285E-04 |
| 9 | -2.7486 | -4.5471E-02 | 1.0553E-02 | 5.6863E-03 | -1.4364E-03 | -1.4541E-04 | 2.9786E-04 | -3.0112E-05 |
| 10 | 0.35031 | -2.9323E-02 | 3.0495E-03 | 6.4844E-04 | -3.3702E-04 | -4.1834E-05 | 8.6652E-06 | -3.3617E-07 |
| 11 | 0 | 1.3047E-02 | 3.6668E-03 | 1.9437E-04 | -1.3873E-04 | -4.3145E-05 | -1.4472E-06 | 1.7401E-06 |
| 12 | -4.1517 | -3.5595E-02 | 4.9524E-03 | 6.3541E-04 | -7.2256E-05 | -1.0687E-05 | -1.0791E-06 | 5.431E-07 |
| 13 | -2.6038 | -3.0856E-02 | 3.285E-03 | -5.9104E-05 | -1.6169E-05 | -1.9702E-06 | 6.4743E-08 | 2.318E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.805 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.17 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
