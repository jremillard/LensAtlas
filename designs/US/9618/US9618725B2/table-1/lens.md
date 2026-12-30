# Miniature camera lens, 6 elements, 4.3485 mm, f/1.9

- lens: US9618725B2/table-1
- source: US9618725B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3485
- f_number: 1.9
- half_field_deg: 37.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.3485 mm at f/1.9, with a half field
of 37.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 37.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.69168 | 0.76 | 1.5441 / 56.12 | element 1, asphere |
| 2 | -42.35455 | 0.03 | air | asphere |
| 3 | infinity | 0.015 | air | stop |
| 4 | 12.48638 | 0.225 | 1.6510 / 21.51 | element 2, asphere |
| 5 | 2.95447 | 0.42 | air | asphere |
| 6 | -4.63794 | 0.225 | 1.6510 / 21.51 | element 3, asphere |
| 7 | -5.50066 | 0.05 | air | asphere |
| 8 | 16.79889 | 0.455 | 1.5441 / 56.12 | element 4, asphere |
| 9 | 86.79160 | 0.41 | air | asphere |
| 10 | -4.28550 | 0.51 | 1.5441 / 56.12 | element 5, asphere |
| 11 | -1.25183 | 0.475 | air | asphere |
| 12 | -2.92443 | 0.33 | 1.5441 / 56.12 | element 6, asphere |
| 13 | 2.33347 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 15 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.45949 | 6.3274E-03 | 1.5264E-02 | -1.0395E-02 | 2.478E-04 | 3.9159E-03 | -8.5773E-04 | -1.0615E-03 |
| 2 | 829.96 | 2.0861E-02 | -1.9514E-03 | 3.0793E-03 | -1.6506E-02 | -1.3018E-03 | 1.4527E-02 | -6.4448E-03 |
| 4 | 48.129 | -5.3876E-03 | 1.4793E-02 | 2.0116E-02 | -4.4671E-02 | 9.4496E-04 | 4.138E-02 | -1.7384E-02 |
| 5 | -2.4275 | -3.8433E-03 | 1.2807E-02 | 2.0226E-02 | -2.575E-02 | -3.3017E-02 | 6.5901E-03 | 4.9819E-02 |
| 6 | 18.254 | 9.4925E-03 | -6.1772E-02 | -7.0539E-03 | 3.4078E-02 | -2.0604E-03 | -5.9864E-02 | 9.107E-02 |
| 7 | 21.906 | 3.4449E-03 | -2.9223E-02 | -3.6054E-03 | 2.1176E-02 | 1.4481E-02 | 5.1382E-03 | 3.8887E-04 |
| 8 | 0 | -8.6559E-02 | 6.6158E-03 | 7.8537E-03 | 2.2689E-03 | 2.3996E-03 | 1.2299E-03 | -1.1378E-03 |
| 9 | 0 | -7.7481E-02 | -1.5909E-02 | 1.5058E-03 | 2.0327E-04 | -1.5218E-03 | -4.0187E-04 | 1.1465E-03 |
| 10 | 4.3819 | -2.5528E-02 | -2.1805E-02 | 1.0223E-02 | -7.7055E-03 | -1.6482E-03 | 5.4047E-04 | 5.245E-04 |
| 11 | -3.7272 | -6.1103E-02 | 2.8581E-02 | -1.4717E-03 | 7.144E-04 | -3.6981E-04 | -7.4073E-05 | 2.4421E-05 |
| 12 | 0 | -1.5656E-02 | 8.3944E-03 | 4.139E-05 | -9.3446E-05 | -4.608E-06 | 5.3866E-07 | 8.1617E-08 |
| 13 | -21.982 | -4.2812E-02 | 9.04E-03 | -1.6867E-03 | 1.1351E-04 | 2.7072E-06 | -2.7941E-08 | -4.6246E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3485 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.85 deg | 3.428 | mm | 0.0686 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
