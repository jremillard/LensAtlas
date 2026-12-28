# Miniature camera lens, 6 elements, 3.996 mm, f/2.2

- lens: US10598900B2/embodiment-3
- source: US10598900B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.996
- f_number: 2.2
- half_field_deg: 44.96
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.996 mm at f/2.2, with a half field of
44.96 degrees.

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
- Half field: 44.96 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 3.425 | 0.26 | 1.64 / 60.08 | 1 in the patent, element 1, asphere |
| 3 | 8.115 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.701 | 0.238 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.599 | 0.398 | air | 4 in the patent, asphere |
| 6 | -20.118 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 7.849 | 0.05 | air | 6 in the patent, asphere |
| 8 | 4.332 | 0.636 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -5.529 | 0.793 | air | 8 in the patent, asphere |
| 10 | 11.701 | 0.514 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.526 | 0.902 | air | 10 in the patent, asphere |
| 12 | -1.734 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.679 | 0.145 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.3321 | 5.6908E-02 | -2.8906E-02 | 3.7481E-02 | 1.606E-02 | -1.0618E-02 | 1.9718E-02 | 0 |
| 3 | -128.32 | 5.6693E-02 | -1.3229E-02 | 5.5291E-02 | 3.1572E-02 | -2.4816E-02 | -3.2351E-02 | 7.0309E-02 |
| 4 | -1.3209 | -1.0433E-01 | 1.9706E-02 | 2.176E-02 | -2.5576E-02 | -9.4703E-04 | 8.1603E-03 | -4.6293E-03 |
| 5 | 0 | -1.1774E-01 | -1.9649E-02 | 1.4323E-02 | -5.899E-03 | -7.5742E-03 | -1.9695E-03 | 2.281E-04 |
| 6 | 0 | -2.805E-02 | -1.7135E-02 | -7.952E-03 | -2.0506E-04 | -3.9491E-05 | 3.0573E-05 | 3.4037E-03 |
| 7 | 35.783 | -6.9149E-02 | 1.5676E-02 | 7.2163E-03 | -1.3555E-02 | 5.3292E-03 | -1.2808E-03 | 0 |
| 8 | -4.0096 | -7.9174E-02 | 4.0319E-02 | -3.7601E-03 | -7.9796E-04 | 6.5868E-04 | -2.6308E-04 | 1.8212E-04 |
| 9 | -5.6493 | -5.841E-02 | -7.2864E-03 | -4.9873E-04 | 2.4374E-03 | -9.6439E-04 | 2.2303E-04 | 4.6933E-04 |
| 10 | 36.268 | -2.6743E-02 | 5.2179E-03 | -3.7022E-03 | 1.2997E-04 | -3.0502E-06 | 7.3089E-06 | -1.4437E-06 |
| 11 | -0.4577 | 2.6452E-02 | 6.7458E-03 | -2.1442E-03 | 2.2058E-04 | -5.8813E-06 | -3.6707E-07 | 4.9676E-08 |
| 12 | -3.1339 | -3.0696E-02 | 6.965E-03 | 8.9448E-05 | -6.8246E-05 | -5.8263E-06 | 1.3942E-06 | -5.3748E-08 |
| 13 | 3.4265 | -2.7461E-02 | 2.9156E-03 | -2.3769E-04 | 6.112E-06 | -4.7059E-06 | 8.1699E-07 | -4.112E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.996 | mm | 0.016 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.96 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
