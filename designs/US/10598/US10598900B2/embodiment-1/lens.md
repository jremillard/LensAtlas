# Miniature camera lens, 6 elements, 4.367 mm, f/2.2

- lens: US10598900B2/embodiment-1
- source: US10598900B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.367
- f_number: 2.2
- half_field_deg: 41.43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.367 mm at f/2.2, with a half field of
41.43 degrees.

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
- Half field: 41.43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.018 | 0.49 | 1.5891 / 61.25 | 1 in the patent, element 1, asphere |
| 3 | 23.282 | 0.04 | air | 2 in the patent, asphere |
| 4 | 5.339 | 0.23 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.127 | 0.298 | air | 4 in the patent, asphere |
| 6 | -4.894 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -8.16 | 0.274 | air | 6 in the patent, asphere |
| 8 | 12.744 | 0.517 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | 25.788 | 0.584 | air | 8 in the patent, asphere |
| 10 | 14.789 | 0.581 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.254 | 0.855 | air | 10 in the patent, asphere |
| 12 | -1.749 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 7.209 | 0.133 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.3321E-03 | 1.058E-02 | -2.489E-02 | 8.647E-03 | 7.5419E-03 | -5.3828E-03 | 0 |
| 3 | 0 | 1.7352E-02 | -2.4483E-02 | 6.9262E-03 | 8.8425E-03 | 7.1183E-03 | -3.7863E-03 | -2.9341E-03 |
| 4 | 4.0968 | -1.2077E-02 | -2.0928E-02 | 2.0158E-02 | 1.5382E-02 | 1.9125E-05 | -3.1501E-03 | -1.4729E-03 |
| 5 | 0 | -5.5418E-02 | -1.294E-02 | -8.3748E-03 | 3.0053E-03 | 8.0006E-03 | 5.5962E-03 | -3.5626E-03 |
| 6 | 13.372 | -1.296E-02 | 4.5117E-02 | -1.8467E-02 | 2.0442E-03 | 1.636E-03 | -4.7762E-05 | 2.2572E-03 |
| 7 | 35.342 | 6.3127E-03 | 7.2389E-02 | 2.4196E-02 | -1.8394E-02 | 1.1173E-03 | -3.5086E-03 | 2.2741E-03 |
| 8 | 0 | -9.4247E-02 | 3.7427E-02 | -1.7271E-03 | -5.5262E-04 | 7.0987E-04 | -2.4163E-04 | 6.2999E-05 |
| 9 | 0 | -9.0736E-02 | 8.8607E-03 | -3.7324E-03 | 2.2236E-03 | -5.5535E-04 | 1.0841E-04 | 8.4727E-05 |
| 10 | 6.9565 | -1.7135E-02 | 1.4806E-03 | -3.0331E-03 | 3.0722E-04 | 1.3165E-05 | 3.1683E-06 | 2.9364E-07 |
| 11 | -0.2936 | 3.7903E-02 | 3.5574E-03 | -2.0688E-03 | 2.6457E-04 | -1.7443E-06 | -3.5962E-07 | -1.8153E-07 |
| 12 | -3.8673 | -3.7254E-02 | 7.592E-03 | 9.6748E-05 | -6.8713E-05 | -6.6451E-06 | 1.258E-06 | -3.9798E-08 |
| 13 | 3.9815 | -2.9138E-02 | 3.4482E-03 | -2.5855E-04 | 3.8974E-06 | -4.6562E-06 | 8.3661E-07 | -4.0576E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.367 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.43 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
