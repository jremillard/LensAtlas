# Miniature camera lens, 6 elements, 4.068 mm, f/2.2

- lens: US10598900B2/embodiment-2
- source: US10598900B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.068
- f_number: 2.2
- half_field_deg: 43.63
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.068 mm at f/2.2, with a half field of
43.63 degrees.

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
- Half field: 43.635 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 2.591 | 0.34 | 1.618 / 63.4 | 1 in the patent, element 1, asphere |
| 3 | 8.533 | 0.035 | air | 2 in the patent, asphere |
| 4 | 2.066 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.716 | 0.408 | air | 4 in the patent, asphere |
| 6 | -35.733 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 9.505 | 0.05 | air | 6 in the patent, asphere |
| 8 | 6.828 | 0.67 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -5.756 | 0.73 | air | 8 in the patent, asphere |
| 10 | 11.939 | 0.558 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.435 | 0.848 | air | 10 in the patent, asphere |
| 12 | -1.715 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.716 | 0.142 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.57141 | 2.6047E-02 | -6.3275E-03 | 2.4015E-02 | 8.5037E-03 | -1.3198E-02 | 1.2815E-02 | 0 |
| 3 | -150 | 4.8135E-02 | -5.037E-03 | 4.6054E-02 | 1.6747E-02 | -2.9394E-02 | -3.4965E-02 | 5.1275E-02 |
| 4 | -0.3967 | -8.3861E-02 | 2.8341E-02 | 3.0493E-02 | -3.1881E-02 | -1.1819E-02 | 5.1764E-03 | 8.3398E-04 |
| 5 | 0 | -1.0038E-01 | 5.4801E-03 | 1.446E-02 | -1.1619E-02 | -1.125E-02 | -3.758E-03 | 1.8606E-03 |
| 6 | 0 | -4.8863E-02 | -1.608E-02 | -1.0849E-02 | -1.0935E-03 | -2.1262E-03 | 1.2708E-04 | 3.4264E-03 |
| 7 | 51.943 | -7.0698E-02 | 1.8325E-02 | 6.942E-03 | -1.3504E-02 | 5.6362E-03 | -4.4551E-04 | 0 |
| 8 | -0.682 | -7.8687E-02 | 4.1878E-02 | -3.4432E-03 | -9.5487E-04 | 5.0389E-04 | -3.322E-04 | 1.7177E-04 |
| 9 | 0.18953 | -6.1646E-02 | -5.1858E-03 | -2.2763E-04 | 1.9608E-03 | -1.2897E-03 | 7.2624E-05 | 4.1712E-04 |
| 10 | 36.041 | -3.1342E-02 | 5.8274E-03 | -3.7344E-03 | 1.4976E-04 | 2.8807E-06 | 7.2883E-06 | -1.4559E-06 |
| 11 | -0.43125 | 2.4762E-02 | 6.8294E-03 | -2.0831E-03 | 2.2964E-04 | -5.4968E-06 | -5.0152E-07 | -1.4456E-08 |
| 12 | -3.1281 | -3.237E-02 | 7.23E-03 | 1.01E-04 | -6.9338E-05 | -6.082E-06 | 1.3722E-06 | -5.0892E-08 |
| 13 | 3.4157 | -2.834E-02 | 3.0246E-03 | -2.3376E-04 | 5.8529E-06 | -4.747E-06 | 8.1636E-07 | -4.0595E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.068 | mm | 0.0163 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.635 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
