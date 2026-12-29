# Zoom lens, 6 elements, 6.91 to 17.27 mm, f/3.21 to 4.59

- lens: US6351337B1/embodiment-2
- source: US6351337B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.91 to 17.27
- f_number: 3.21 to 4.59
- half_field_deg: 32.05 to 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 6
elements and 6 aspheric surfaces. The focal length is 6.91 to 17.27 mm at f/3.21 to 4.59, with a
half field of 32.05 to 13.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.91 | 3.21 | 32.05 | 17.55 | 3.06 | 2 | 3.865767 |
| 2 | 17.27 | 4.59 | 13.2 | 2.18 | 3.06 | 9.85 | 3.843369 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.413 | 2 | 1.7433 / 49.3 | element 1, asphere |
| 2 | 5.936 | 2.49 | air |  |
| 3 | 11.059 | 2.29 | 1.80518 / 25.5 | element 2, asphere |
| 4 | 15.241 | d4 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 5.914 | 1.98 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -51.916 | 0.15 | air |  |
| 8 | 33.038 | 2.03 | 1.5938 / 61.4 | element 4, asphere |
| 9 | -13.384 | 0.29 | air | asphere |
| 10 | -21.131 | 0.7 | 1.69894 / 30.1 | element 5 |
| 11 | 4.407 | d11 | air |  |
| 12 | 10.013 | 2.12 | 1.51823 / 58.9 | element 6 |
| 13 | -50.945 | d13 | air |  |
| 14 | infinity | 3 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.06012 | 6.58996E-05 | -1.20277E-07 | -1.95387E-08 | 1.71622E-10 |
| 3 | 2.14424 | -4.99897E-04 | -2.89848E-06 | 1.47534E-08 | 5.65755E-12 |
| 4 | -1.27497 | -5.00231E-04 | 2.84148E-07 | -3.81961E-08 | -2.40974E-10 |
| 6 | -0.84213 | 1.19717E-04 | 4.2955E-07 | 2.92038E-09 | -9.66526E-11 |
| 8 | -0.01455 | -3.76672E-04 | -2.71478E-07 | -9.7309E-11 | -7.0919E-11 |
| 9 | -2.80311 | 1.31626E-04 | -1.94544E-06 | -5.85132E-09 | -1.3602E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.91 | mm | 0.0276 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 17.27 | mm | 0.0691 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
