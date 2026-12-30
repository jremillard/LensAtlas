# Zoom lens, 15 elements, 29 to 68 mm, f/2.8

- lens: US5568323A/table-1
- source: US5568323A
- example: Table 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 68
- f_number: 2.8
- half_field_deg: 37.8 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements
and 2 aspheric surfaces. The focal length is 29 to 68 mm at f/2.8, with a half field of 37.8 to 17.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 2.8 | 37.8 | 47.73 | 1.1 | 15.16 | 39.717682 |
| 2 | 50 | 2.8 | 23.2 | 13.37 | 12.31 | 8.1 | 46.775062 |
| 3 | 68 | 2.8 | 17.3 | 1.53 | 21.79 | 2.66 | 52.230239 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.329 | 2.08 | 1.7859 / 44.2 | element 1 |
| 2 | 33.552 | 0.13 | 1.5201 / 50.8 | element 2 |
| 3 | 29.66 | 10.78 | air | asphere |
| 4 | -168.59 | 2 | 1.7725 / 49.6 | element 3 |
| 5 | 84.817 | 0.2 | air |  |
| 6 | 64.136 | 5.87 | 1.84666 / 23.9 | element 4 |
| 7 | -1170 | d7 | air |  |
| 8 | 40.9 | 0.1 | 1.5201 / 50.8 | element 5, asphere |
| 9 | 40.9 | 6.8 | 1.48749 / 70.2 | element 6 |
| 10 | -263.618 | 3.73 | air |  |
| 11 | 100.246 | 1.7 | 1.80518 / 25.4 | element 7 |
| 12 | 32.457 | 6.5 | 1.48749 / 70.2 | element 8 |
| 13 | 617.603 | 0.1 | air |  |
| 14 | 51.821 | 5.18 | 1.6968 / 55.5 | element 9 |
| 15 | -305 | d15 | air |  |
| 16 | infinity | 1.51 | air | stop in the patent, stop |
| 17 | -3666.343 | 3.5 | 1.80518 / 25.4 | 16 in the patent, element 10 |
| 18 | -41.45 | 1.5 | 1.53172 / 48.9 | 17 in the patent, element 11 |
| 19 | 41.45 | 3.6 | air | 18 in the patent |
| 20 | -32.725 | 1.8 | 1.53172 / 48.9 | 19 in the patent, element 12 |
| 21 | -146.696 | d21 | air | 20 in the patent |
| 22 | 4545.063 | 4.44 | 1.5924 / 68.3 | 21 in the patent, element 13 |
| 23 | -30.134 | 0.1 | air | 22 in the patent |
| 24 | 111.252 | 3.9 | 1.5924 / 68.3 | 23 in the patent, element 14 |
| 25 | -74 | 2.18 | air | 24 in the patent |
| 26 | -28.7 | 1.6 | 1.7552 / 27.5 | 25 in the patent, element 15 |
| 27 | -90.1 | d27 | air | 26 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.9966E-06 | -4.1814E-09 | 2.9596E-12 | -7.5317E-15 |
| 8 | 0 | -2.9949E-06 | -6.8772E-10 | 8.227E-13 | -2.0241E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.72 | mm | 0.159 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
