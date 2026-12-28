# Miniature camera lens, 4 elements, 2.143 mm, f/2.41

- lens: US8817390B2/embodiment-1
- source: US8817390B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.143
- f_number: 2.41
- half_field_deg: 36.91
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 4 elements
and 8 aspheric surfaces. The focal length is 2.143 mm at f/2.41, with a half field of 36.91 degrees.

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
- Half field: 36.91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.034 | air | stop in the patent, stop |
| 2 | 1.4685 | 0.586 | 1.534622 / 56.1603 | 1 in the patent, element 1, asphere |
| 3 | -1.4872 | 0.268 | air | 2 in the patent, asphere |
| 4 | -0.5655 | 0.27 | 1.635489 / 23.9114 | 3 in the patent, element 2, asphere |
| 5 | -1.2411 | 0.054 | air | 4 in the patent, asphere |
| 6 | -8.7135 | 0.4988 | 1.534622 / 56.1603 | 5 in the patent, element 3, asphere |
| 7 | -0.5154 | 0.0381 | air | 6 in the patent, asphere |
| 8 | -106.5454 | 0.3 | 1.534622 / 56.1603 | 7 in the patent, element 4, asphere |
| 9 | 0.5687 | 0.28 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.514798 / 54.1983 | 9 in the patent |
| 11 | infinity | 0.4244 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.179E-01 | -7.746E-01 | 2.453E+00 | -1.367E+01 | 0 | 0 | 0 |
| 3 | -26.3 | -1.304E+00 | 1.496E+00 | -1.059E+00 | -3.647E+00 | 1.447E+00 | 0 | 0 |
| 4 | -0.311 | 6.668E-01 | -2.5E+00 | 3.525E+01 | -1.084E+02 | 1.227E+02 | 0 | 0 |
| 5 | -1.63 | 8.918E-03 | 2.435E+00 | -1.255E+01 | 4.448E+01 | -7.945E+01 | 5.302E+01 | 0 |
| 6 | 0 | -1.262E-01 | 2.018E+00 | -1.029E+01 | 2.359E+01 | -2.444E+01 | 7.624E+00 | 0 |
| 7 | -4.8 | -4.535E-01 | 2.619E+00 | -7.665E+00 | 1.211E+01 | -7.822E+00 | 3.97E-01 | 9.976E-01 |
| 8 | 0 | -1.093E-01 | -6.658E-01 | 1.092E+00 | -5.954E-01 | 1.011E-01 | 0 | 0 |
| 9 | -6.7 | -4.872E-01 | 9.329E-01 | -1.806E+00 | 2.293E+00 | -1.749E+00 | 7.21E-01 | -1.244E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.143 | mm | 0.00857 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.479 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.922 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.999 | mm | 0.00799 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.053 | mm | 0.00842 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.91 deg | 1.61 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
