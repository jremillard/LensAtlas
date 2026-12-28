# Miniature camera lens, 6 elements, 3.795 mm, f/2.13

- lens: US10598896B2/embodiment-3
- source: US10598896B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.795
- f_number: 2.13
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.795 mm at f/2.13, with a half field of
37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 2.526 | 0.23 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.343 | 0.04 | air | 2 in the patent, asphere |
| 4 | 1.216 | 0.903 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -3.795 | 0.407 | air | 4 in the patent, asphere |
| 6 | -1.807 | 0.509 | 2.0018 / 19.32 | 5 in the patent, element 3, asphere |
| 7 | -4.095 | 0.229 | air | 6 in the patent, asphere |
| 8 | -1.746 | 0.315 | 1.8513 / 40.1 | 7 in the patent, element 4, asphere |
| 9 | -1.955 | 0.035 | air | 8 in the patent, asphere |
| 10 | 2.381 | 0.767 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -3.396 | 0.583 | air | 10 in the patent, asphere |
| 12 | -2.371 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 2.619 | 0.222 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -32.375 | 3.3585E-02 | -1.5417E-01 | 4.21E-02 | -1.3475E-02 | -5.1966E-02 | 1.7488E-01 | -9.8606E-02 |
| 3 | -14.546 | -1.9253E-01 | 7.0772E-03 | 4.141E-02 | 3.4373E-02 | -1.083E-01 | 1.8773E-01 | -8.9667E-02 |
| 4 | -9.365 | -2.5604E-02 | 7.0388E-03 | 3.0833E-03 | 7.0609E-02 | -4.1197E-03 | -5.4397E-02 | 2.0521E-02 |
| 5 | -2.4928 | -7.3103E-02 | -1.3831E-03 | -7.105E-03 | -3.6786E-02 | 6.857E-02 | -3.4291E-02 | 3.775E-03 |
| 6 | -2.5185 | -2.2221E-01 | 1.1619E-01 | 5.4009E-02 | -1.2766E-01 | 1.8496E-02 | 7.9456E-02 | -4.5615E-02 |
| 7 | -10.827 | -1.6674E-01 | 1.5338E-01 | -5.0452E-02 | -7.6826E-03 | 1.7292E-03 | -5.8564E-04 | 1.0507E-03 |
| 8 | 0.28258 | 9.9412E-02 | -8.1444E-03 | 2.1413E-02 | -1.3178E-02 | -3.0599E-03 | 3.9545E-03 | -1.0417E-03 |
| 9 | -4.8365 | -2.5134E-02 | 5.7099E-03 | 2.5832E-03 | -5.3606E-04 | 1.4674E-03 | 1.0616E-03 | -6.2845E-04 |
| 10 | -0.66275 | -7.4725E-02 | 3.0278E-02 | -1.3553E-02 | 2.8822E-03 | -2.7127E-04 | 3.8311E-05 | -1.3067E-05 |
| 11 | 1.0505 | 9.6169E-02 | -3.1376E-02 | 4.4985E-03 | 1.1718E-04 | -6.9022E-05 | -1.1562E-05 | 2.169E-06 |
| 12 | -7.3796 | -6.7003E-02 | 9.4123E-03 | 1.7279E-03 | -4.8632E-05 | -3.6262E-05 | -6.9149E-06 | 9.8792E-07 |
| 13 | -13.409 | -4.0739E-02 | 8.3146E-03 | -9.3281E-04 | -1.4135E-06 | 6.5939E-06 | 6.9482E-07 | -1.3192E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.795 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.9 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
