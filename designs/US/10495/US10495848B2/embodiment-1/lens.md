# Miniature camera lens, 6 elements, 3.746 mm, f/1.8

- lens: US10495848B2/embodiment-1
- source: US10495848B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.746
- f_number: 1.8
- half_field_deg: 43.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.746 mm at f/1.8, with a half field of
43.15 degrees.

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
- Half field: 43.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.118 | air | stop in the patent, stop |
| 2 | 2.741 | 0.616 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 6.433 | 0.064 | air | 2 in the patent, asphere |
| 4 | 5.529 | 0.526 | 1.703651 / 53.2 | 3 in the patent, element 2, asphere |
| 5 | -24.268 | 0.087 | air | 4 in the patent, asphere |
| 6 | -4.877 | 0.338 | 1.615 / 25.3 | 5 in the patent, element 3, asphere |
| 7 | -2.568 | 0.125 | air | 6 in the patent, asphere |
| 8 | -1.481 | 0.248 | 1.615 / 25.3 | 7 in the patent, element 4, asphere |
| 9 | -11.706 | 0.053 | air | 8 in the patent, asphere |
| 10 | 5.569 | 0.923 | 1.71 / 64.44 | 9 in the patent, element 5, asphere |
| 11 | -2.139 | 0.777 | air | 10 in the patent, asphere |
| 12 | -2.289 | 0.519 | 1.526 / 53.1 | 11 in the patent, element 6, asphere |
| 13 | 3.434 | 0.45 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.316 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1238 | -1.3805123E-02 | -2.2448681E-02 | 4.59387E-05 | -2.2166913E-02 | 3.0191684E-02 | -1.6419548E-02 | 9.23443E-04 |
| 3 | 20.427 | -2.0653858E-01 | 6.6300881E-02 | -2.685536E-02 | 1.1021177E-02 | -1.655978E-03 | -2.300703E-03 | 7.94407E-06 |
| 4 | 18.307 | -1.7848152E-01 | 2.7297274E-02 | 1.9085656E-02 | -2.0627559E-02 | 1.0426115E-02 | -1.2097882E-02 | 7.77135E-04 |
| 5 | 5.749 | -1.0039363E-01 | -1.6723803E-01 | 1.6412296E-01 | -5.1941211E-02 | 2.897416E-03 | -1.14998E-03 | 2.24499E-04 |
| 6 | 9.3107 | -5.9255999E-02 | -1.7459436E-01 | 1.3693477E-01 | 4.040311E-03 | -9.304047E-03 | -3.161017E-03 | 1.089778E-03 |
| 7 | -2.1132 | -3.3251285E-02 | -8.4987118E-02 | 8.3777506E-02 | -1.7673857E-02 | 2.626386E-03 | -2.143612E-03 | 3.4258E-04 |
| 8 | -0.19162 | -1.2633659E-02 | 5.8159045E-02 | 2.780978E-02 | -1.3554563E-02 | -5.348281E-03 | 2.4E-03 | 1.68E-05 |
| 9 | -24.753 | -7.3575048E-02 | 8.1804374E-02 | -1.7055372E-02 | -4.89647E-04 | 1.172984E-03 | -1.57E-04 | -7.61E-06 |
| 10 | 10.36 | -5.0765478E-02 | 2.1806027E-02 | -2.1823133E-02 | 7.065685E-03 | -9.19E-04 | -2.81E-06 | 6.85E-05 |
| 11 | -0.013911 | 9.45528E-02 | -2.9324874E-02 | 2.724453E-03 | -8E-05 | -2.32E-04 | 7.58E-05 | 1.73E-05 |
| 12 | -0.38524 | 9.45528E-02 | -5.5487414E-02 | 2.4270226E-02 | -7.27191E-03 | 9.35001E-04 | 1.57E-04 | -3.76E-05 |
| 13 | -0.65177 | 3.6439696E-02 | 6.69448E-03 | -4.20586E-04 | -4.37E-05 | 1.12E-05 | -8.26E-07 | 1.79E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.746 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.15 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
