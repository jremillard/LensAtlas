# Miniature camera lens, 6 elements, 3.335 mm, f/2

- lens: US10996446B2/embodiment-2
- source: US10996446B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.335
- f_number: 2
- half_field_deg: 41.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.335 mm at f/2, with a half field of
41.29 degrees.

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
- Half field: 41.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop in the patent, stop |
| 2 | 1.887 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.297 | 0.086 | air | 2 in the patent, asphere |
| 4 | 2.103 | 0.255 | 1.801 / 34.967 | 3 in the patent, element 2, asphere |
| 5 | 4.362 | 0.041 | air | 4 in the patent, asphere |
| 6 | 2.638 | 0.457 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | -50.386 | 0.509 | air | 6 in the patent, asphere |
| 8 | -6.185 | 0.371 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.191 | 0.414 | air | 8 in the patent, asphere |
| 10 | -0.749 | 0.252 | 1.671 / 19.243 | 9 in the patent, element 5, asphere |
| 11 | -1.086 | 0.03 | air | 10 in the patent, asphere |
| 12 | 2.122 | 1.014 | 1.8 / 42.225 | 11 in the patent, element 6, asphere |
| 13 | 1.834 | 0.747 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.5006 | -1.5074E-01 | 1.7427E-01 | -2.1633E-01 | 1.4691E-01 | 8.2133E-02 | -1.1831E-01 | 1.5853E-02 |
| 3 | -2.689 | -1.6164E-01 | 2.1027E-01 | -6.7202E-02 | -3.4949E-01 | 1.1378E-01 | 6.4296E-01 | -4.7071E-01 |
| 4 | 3.291 | -1.3142E-01 | 1.8456E-01 | -2.2326E-01 | -8.6966E-02 | -2.4112E-02 | -1.329E-01 | 2.6829E-01 |
| 5 | -114.23 | 1.18E-01 | 3.9413E-02 | 1.0569E-01 | -2.6261E-01 | -2.6381E-01 | 3.1263E-01 | 1.1317E-01 |
| 6 | 5.919 | -9.5254E-02 | 2.4481E-01 | -3.124E-01 | -5.4178E-02 | 1.1361E-01 | 1.083E-01 | -1.8147E-01 |
| 7 | 123.91 | -7.9987E-02 | -2.5888E-02 | -4.7378E-02 | -4.0224E-03 | 3.1609E-03 | 8.5622E-02 | -1.1346E-01 |
| 8 | -42.279 | -1.1727E-01 | -4.9451E-02 | -2.8796E-02 | -2.2574E-02 | 5.7693E-02 | 4.4114E-02 | -3.0828E-02 |
| 9 | 2.2671 | -5.2966E-02 | 1.1175E-02 | -2.25E-02 | -1.2881E-02 | 2.867E-02 | 2.8951E-02 | -1.2793E-02 |
| 10 | -3.4708 | -8.3119E-02 | -4.7285E-03 | -1.5842E-02 | 1.0327E-02 | 1.008E-02 | -1.2341E-03 | -7.1985E-03 |
| 11 | -2.6553 | -2.0123E-02 | -1.0293E-02 | 8.8199E-03 | 3.1646E-03 | 1.2078E-03 | 6.1076E-04 | -3.9624E-04 |
| 12 | -21.464 | -1.0894E-01 | 1.7966E-02 | 6.8163E-04 | 7.7965E-05 | -1.6962E-05 | -2.688E-05 | 3.599E-06 |
| 13 | -7.3414 | -5.2509E-02 | 1.1873E-02 | -2.083E-03 | 1.5818E-04 | 1.6034E-06 | -8.5124E-07 | 1.073E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.335 | mm | 0.0133 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.29 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
