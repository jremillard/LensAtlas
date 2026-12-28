# Miniature camera lens, 6 elements, 3.801 mm, f/2.1

- lens: US10353181B1/embodiment-2
- source: US10353181B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.801
- f_number: 2.1
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.801 mm at f/2.1, with a half field of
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
| 2 | 2.784 | 0.24 | 1.8052 / 25.46 | 1 in the patent, element 1, asphere |
| 3 | 1.872 | 0.083 | air | 2 in the patent, asphere |
| 4 | 1.708 | 0.626 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -7.119 | 0.511 | air | 4 in the patent, asphere |
| 6 | 5.876 | 0.23 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 3.245 | 0.498 | air | 6 in the patent, asphere |
| 8 | -2.119 | 0.645 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.267 | 0.035 | air | 8 in the patent, asphere |
| 10 | 11.263 | 0.751 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.484 | 0.389 | air | 10 in the patent, asphere |
| 12 | -2.676 | 0.24 | 1.7725 / 49.5 | 11 in the patent, element 6, asphere |
| 13 | 2.419 | 0.242 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -18.854 | -9.8953E-03 | -4.5272E-02 | -4.0309E-02 | 5.9657E-02 | 2.4232E-02 | -8.9517E-02 | 4.5251E-02 |
| 3 | -9.4784 | -2.7326E-03 | -3.0608E-02 | -7.7578E-02 | 9.5527E-02 | -2.3091E-02 | -3.5848E-02 | 2.2228E-02 |
| 4 | -6.2631 | 8.9651E-02 | 1.6847E-02 | -4.9919E-02 | 4.7746E-02 | -3.6561E-03 | -1.183E-02 | 3.8317E-03 |
| 5 | 0 | -3.9533E-02 | 4.5407E-02 | 1.3414E-02 | -1.7404E-02 | 2.8766E-02 | -2.442E-02 | 3.8953E-03 |
| 6 | 0 | -2.806E-01 | 1.4223E-02 | 6.2107E-02 | -6.0593E-02 | 5.7732E-03 | 5.7552E-02 | -4.1778E-02 |
| 7 | 0 | -2.2908E-01 | 5.3218E-02 | -3.6985E-03 | 5.3853E-03 | 2.5471E-03 | -5.1965E-04 | 2.7769E-04 |
| 8 | 1.6542 | 4.5729E-02 | -3.1171E-02 | -7.5957E-03 | -7.9603E-03 | 1.0636E-03 | 4.8293E-03 | 2.6509E-03 |
| 9 | -2.3784 | -6.4976E-02 | 9.134E-04 | -1.4212E-03 | -4.4904E-03 | -4.3892E-04 | 4.6265E-04 | 3.1612E-04 |
| 10 | 0 | -4.0861E-02 | 1.1557E-02 | -1.7773E-03 | -9.7843E-04 | 7.6569E-05 | 7.9874E-05 | -1.5202E-05 |
| 11 | 0 | 1.5127E-02 | -1.1891E-03 | -2.5835E-04 | -1.8658E-04 | -1.7946E-05 | 9.5479E-06 | 5.9978E-06 |
| 12 | -7.2924 | -4.8089E-02 | 3.2088E-03 | 7.8928E-04 | -3.5423E-05 | -8.9038E-06 | -1.6798E-06 | 1.0489E-06 |
| 13 | -11.978 | -3.6125E-02 | 5.5494E-03 | -3.7752E-04 | -2.601E-05 | 9.3413E-07 | 4.7708E-07 | -3.0097E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.801 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.23 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- Surface 12 A16 is misprinted '1 0489E-06' and read as 1.0489e-06.
