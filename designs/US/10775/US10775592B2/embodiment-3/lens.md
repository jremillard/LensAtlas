# Miniature camera lens, 6 elements, 4.14 mm, f/1.9

- lens: US10775592B2/embodiment-3
- source: US10775592B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 1.9
- half_field_deg: 40.31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.14 mm at f/1.9, with a half field of
40.31 degrees.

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
- Half field: 40.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.188 | air | stop in the patent, stop |
| 2 | 2.603 | 0.341 | 1.731 / 30 | 1 in the patent, element 1, asphere |
| 3 | 2.749 | 0.046 | air | 2 in the patent, asphere |
| 4 | 3.343 | 0.563 | 1.6183 / 70 | 3 in the patent, element 2, asphere |
| 5 | 21.47 | 0.046 | air | 4 in the patent, asphere |
| 6 | 5.957 | 0.313 | 1.5774 / 24.62 | 5 in the patent, element 3, asphere |
| 7 | 2.772 | 0.214 | air | 6 in the patent, asphere |
| 8 | 5.553 | 0.342 | 1.7597 / 70 | 7 in the patent, element 4, asphere |
| 9 | -95.265 | 0.609 | air | 8 in the patent, asphere |
| 10 | -2.793 | 0.25 | 1.5634 / 40 | 9 in the patent, element 5, asphere |
| 11 | -7.319 | 0.324 | air | 10 in the patent, asphere |
| 12 | 1.178 | 0.862 | 1.591 / 50.13 | 11 in the patent, element 6, asphere |
| 13 | 1.177301 | 0.649 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.645 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.34617 | -1.3023476E-02 | 4.487874E-03 | -1.3700595E-02 | 1.4186568E-02 | -9.807063E-03 | 4.026308E-03 | -8.98585E-04 |
| 3 | 3.3004 | -2.3462833E-02 | -4.7673365E-02 | 3.6480878E-02 | 3.30182E-03 | -1.4852796E-02 | 3.151778E-03 | -1.005454E-03 |
| 4 | 4.7953 | 1.4597571E-02 | -4.3380374E-02 | 8.99128E-04 | 4.2649544E-02 | -2.2782598E-02 | -2.5358E-04 | -5.62188E-04 |
| 5 | 258.91 | -1.7564025E-02 | 1.041552E-02 | -1.2355187E-01 | 7.8436742E-02 | 1.617067E-02 | -1.483808E-02 | -3.42991E-04 |
| 6 | 17.826 | -1.1316132E-01 | 3.11992E-03 | -3.9351996E-02 | -3.4433868E-02 | 8.5964521E-02 | -3.0888705E-02 | 8.81102E-04 |
| 7 | -27.809 | -1.0572507E-02 | 2.9798457E-02 | -1.4243037E-01 | 1.9794894E-01 | -1.2721771E-01 | 3.2079474E-02 | -1.26782E-03 |
| 8 | -85.079 | -2.7131463E-02 | -6.507495E-03 | 6.8924451E-02 | -5.9832344E-02 | -1.996571E-03 | 2.6329364E-02 | -1.0193212E-02 |
| 9 | 962.12 | -1.2185221E-02 | -7.355078E-02 | 1.2831081E-01 | -9.694177E-02 | 4.1535779E-02 | -7.500804E-03 | -2.65839E-04 |
| 10 | -29.665 | 9.6071842E-02 | -3.0034378E-01 | 3.966953E-01 | -4.365072E-01 | 3.0540911E-01 | -1.1618529E-01 | 1.7812758E-02 |
| 11 | 12.621 | -1.4818897E-01 | 2.1018292E-01 | -2.6180718E-01 | 1.7488738E-01 | -6.5056622E-02 | 1.27E-02 | -9.57E-04 |
| 12 | -4.9547 | -1.4818897E-01 | 2.8817405E-02 | -3.5601E-03 | 2.88463E-05 | 4.46E-05 | 2.51E-06 | -1.03E-06 |
| 13 | -3.9017 | -1.2130353E-01 | 1.7727742E-02 | -2.740312E-03 | 1.78701E-04 | 2.24E-06 | -7.37E-07 | 1.56E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.31 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.19884): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
