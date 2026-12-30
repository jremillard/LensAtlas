# Zoom lens, 9 elements, 6.28 to 16.60 mm, f/2.9 to 5.5

- lens: US7417800B2/table-1
- source: US7417800B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 16.60
- f_number: 2.9 to 5.5
- half_field_deg: 31 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 5 aspheric
surfaces. The focal length is 6.28 to 16.60 mm at f/2.9 to 5.5, with a half field of 31 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.9 | 31 | 12.6 | 3.5 | 1.93 | 3.31 | 0.619481 |
| 2 | 10.20 | 4.1 | 19.6 | 6.92 | 6.67 | 6.79 | 0.97 | 0.625142 |
| 3 | 16.60 | 5.5 | 12.1 | 0.5 | 4.71 | 14.46 | 1.67 | 0.651586 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.8061 / 40.9 | element 1 |
| 2 | 7.332 | 2.05 | air | asphere |
| 3 | infinity | 6.8 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.27 | air |  |
| 5 | 18.001 | 0.7 | 1.77187 / 49.7 | element 2 |
| 6 | 11.055 | 1.43 | 1.84666 / 23.8 | element 3 |
| 7 | 28.619 | d7 | air |  |
| 8 | 8.253 | 1.62 | 1.58636 / 60.9 | element 4, asphere |
| 9 | -45.392 | 1.35 | air | asphere |
| 10 | 5.185 | 1.41 | 1.48749 / 70.2 | element 5 |
| 11 | 10.184 | 0.6 | 1.80518 / 25.4 | element 6 |
| 12 | 3.472 | 0.22 | air |  |
| 13 | 3.672 | 1.2 | 1.69305 / 30.9 | element 7 |
| 14 | 4.256 | d14 | air |  |
| 15 | 11.421 | 1.27 | 1.52969 / 59.9 | element 8 |
| 16 | 39.148 | d16 | air |  |
| 17 | -250.942 | 2.01 | 1.6 / 62 | element 9, asphere |
| 18 | -15.309 | d18 | air | asphere |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.51 | air |  |
| 21 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -0.00024193 | -4.5186e-06 | -1.4441e-08 |
| 8 | 0 | -5.2281e-05 | 3.3736e-07 |  |
| 9 | 0 | 0.00017982 |  |  |
| 17 | 0 | -0.00067128 |  |  |
| 18 | 0 | -0.00031484 | -4.8228e-06 | 3.5895e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 10.20 | mm | 0.0408 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 16.60 | mm | 0.0664 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.0383 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0457 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0801 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
