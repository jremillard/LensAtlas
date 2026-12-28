# Miniature camera lens, 6 elements, 4.046 mm, f/2.2

- lens: US10795124B2/embodiment-3
- source: US10795124B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.046
- f_number: 2.2
- half_field_deg: 43.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.046 mm at f/2.2, with a half field of
43.74 degrees.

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
- Half field: 43.745 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 2.39 | 0.333 | 1.603 / 65.44 | 1 in the patent, element 1, asphere |
| 3 | 6.409 | 0.086 | air | 2 in the patent, asphere |
| 4 | 2.556 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 2.168 | 0.437 | air | 4 in the patent, asphere |
| 6 | -13.281 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 10.054 | 0.05 | air | 6 in the patent, asphere |
| 8 | 10.979 | 0.57 | 1.7725 / 49.47 | 7 in the patent, element 4, asphere |
| 9 | -5.372 | 0.843 | air | 8 in the patent, asphere |
| 10 | 24.48 | 0.461 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.639 | 0.864 | air | 10 in the patent, asphere |
| 12 | -1.954 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.687 | 0.138 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.87349 | 2.3158E-02 | -1.2092E-03 | 2.1029E-02 | 4.2457E-03 | -1.468E-02 | 1.4446E-02 | 0 |
| 3 | -122.59 | 4.6431E-02 | -1.6223E-02 | 3.0948E-02 | 2.84E-02 | -1.8497E-02 | -4.0887E-02 | 4.3922E-02 |
| 4 | 1.0455 | -8.1629E-02 | 3.3655E-02 | 1.3709E-02 | -1.8418E-02 | -8.9455E-03 | 5.4872E-03 | 1.6026E-03 |
| 5 | 0 | -6.7558E-02 | 2.3084E-03 | 1.1694E-02 | -5.2164E-03 | -1.4002E-02 | 2.8051E-03 | 1.0565E-03 |
| 6 | 0 | -6.3605E-02 | -3.1305E-02 | 4.4213E-03 | -6.1023E-03 | -8.1658E-03 | -8.6381E-04 | 7.2835E-03 |
| 7 | 55.653 | -8.6267E-02 | 2.6032E-02 | 4.5759E-03 | -1.2158E-02 | 6.8646E-03 | -1.5899E-03 | 0 |
| 8 | 20.055 | -7.7263E-02 | 3.8303E-02 | -3.1282E-03 | -6.8602E-04 | 7.6903E-04 | -2.0767E-04 | 8.2176E-05 |
| 9 | -4.4568 | -6.0234E-02 | 2.1318E-03 | -3.0737E-03 | 4.0368E-03 | -1.5067E-03 | 1.2273E-04 | 3.5049E-04 |
| 10 | 78.757 | -2.6292E-02 | 5.1543E-03 | -3.4057E-03 | 1.4748E-04 | 1.5077E-05 | 1.5175E-05 | -1.7869E-06 |
| 11 | -0.64967 | 2.8082E-02 | 6.0052E-03 | -2.1365E-03 | 2.2805E-04 | -5.9911E-06 | -5.3433E-07 | 1.7375E-08 |
| 12 | -3.9653 | -3.1272E-02 | 6.779E-03 | 1.0657E-04 | -7.0297E-05 | -5.5137E-06 | 1.422E-06 | -6.0635E-08 |
| 13 | 3.5067 | -3.0121E-02 | 2.947E-03 | -2.4536E-04 | 7.6985E-06 | -4.3309E-06 | 7.7191E-07 | -4.088E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.046 | mm | 0.0162 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.745 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
