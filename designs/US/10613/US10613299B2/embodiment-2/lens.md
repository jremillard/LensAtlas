# Miniature camera lens, 6 elements, 3.803 mm, f/2.1

- lens: US10613299B2/embodiment-2
- source: US10613299B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.803
- f_number: 2.1
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.803 mm at f/2.1, with a half field of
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
- Half field: 38.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.381 | 0.24 | 1.8052 / 25.46 | 1 in the patent, element 1, asphere |
| 3 | 1.662 | 0.047 | air | 2 in the patent, asphere |
| 4 | 1.595 | 0.632 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -7.638 | 0.63 | air | 4 in the patent, asphere |
| 6 | -189.407 | 0.302 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 5.11 | 0.31 | air | 6 in the patent, asphere |
| 8 | -2.364 | 0.421 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.567 | 0.035 | air | 8 in the patent, asphere |
| 10 | 19.583 | 0.577 | 1.8014 / 45.45 | 9 in the patent, element 5, asphere |
| 11 | -3.954 | 0.633 | air | 10 in the patent, asphere |
| 12 | -1.752 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.368 | 0.195 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.508 | -9.8842E-04 | -4.5706E-02 | -4.0848E-02 | 6.5219E-02 | 2.9731E-02 | -1.1212E-01 | 5.9954E-02 |
| 3 | -5.2492 | -9.7688E-03 | -3.36E-02 | -6.28E-02 | 9.6851E-02 | -3.9538E-02 | -1.9448E-02 | 1.8804E-02 |
| 4 | -3.8591 | 6.1725E-02 | 7.4145E-03 | -3.7191E-02 | 4.6431E-02 | -8.7247E-03 | -1.2856E-02 | 5.2166E-03 |
| 5 | 0 | -2.8196E-02 | 1.2492E-02 | 3.3996E-02 | -3.4963E-02 | 2.4279E-02 | -2.1035E-02 | 6.4565E-03 |
| 6 | 0 | -2.3051E-01 | 2.9344E-02 | 5.0414E-02 | -7.8596E-02 | 6.2519E-03 | 6.7083E-02 | -4.1016E-02 |
| 7 | 0 | -1.8545E-01 | 5.666E-02 | -1.7043E-02 | 1.0955E-03 | 4.5177E-03 | 1.1194E-03 | 4.2315E-04 |
| 8 | 2.029 | 5.3824E-02 | -3.3667E-02 | 1.0399E-02 | 1.2569E-03 | -1.2752E-04 | 1.0571E-03 | 1.4045E-03 |
| 9 | -3.0784 | -5.0236E-02 | 1.2178E-02 | 5.672E-03 | -1.9087E-03 | -1.3241E-04 | 2.854E-04 | 2.161E-05 |
| 10 | 0 | -1.2917E-02 | 8.26E-03 | -1.1535E-03 | -4.9243E-04 | 3.4718E-05 | 3.1165E-05 | -8.2163E-06 |
| 11 | 0 | 7.9107E-03 | 3.8585E-03 | 4.7134E-04 | -1.7946E-04 | -5.7894E-05 | -3.4626E-06 | 2.4522E-06 |
| 12 | -4.4735 | -4.1329E-02 | 3.8142E-03 | 7.2258E-04 | -1.5972E-05 | 3.139E-06 | -7.4828E-07 | -2.561E-08 |
| 13 | -0.87071 | -3.8195E-02 | 3.9255E-03 | -9.1729E-05 | -3.0446E-05 | -2.0278E-06 | 2.7469E-07 | 1.2907E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.803 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.23 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
