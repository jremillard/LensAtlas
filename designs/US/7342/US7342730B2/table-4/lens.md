# Zoom lens, 12 elements, 4.16 to 32.01 mm, f/2.87 to 4.12

- lens: US7342730B2/table-4
- source: US7342730B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.16 to 32.01
- f_number: 2.87 to 4.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens optical system". It has 12
elements and 4 aspheric surfaces. The focal length is 4.16 to 32.01 mm at f/2.87 to 4.12. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.16 | 2.87 | not given | 1.5 | 16.759 | 1 | 3.033 | 2.577 | 1.099768 |
| 2 | 11.5 | 3.21 | not given | 15.267 | 5.723 | 3.462 | 8.103 | 4.181 | 1.101303 |
| 3 | 32.01 | 4.12 | not given | 31.226 | 1 | 1 | 17.236 | 4.413 | 1.106475 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.532 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 20.576 | 6.84 | 1.70154 / 41.1 | element 2 |
| 3 | 193.315 | d3 | air |  |
| 4 | 40.609 | 0.9 | 1.883 / 41 | element 3 |
| 5 | 8.45 | 2.89 | air |  |
| 6 | 239.555 | 1 | 1.805 / 40.7 | element 4 |
| 7 | 7.171 | 1.58 | air | asphere |
| 8 | 12.764 | 2.96 | 1.84666 / 23.8 | element 5 |
| 9 | -25.516 | 0.57 | air |  |
| 10 | -14.295 | 0.8 | 1.7725 / 49.6 | element 6 |
| 11 | -1129.831 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 8.612 | 2.58 | 1.58913 / 61.3 | element 7, asphere |
| 14 | -59.694 | 0.1 | air | asphere |
| 15 | 11.938 | 3.23 | 1.497 / 81.6 | element 8 |
| 16 | 28.61 | 1 | 1.84666 / 23.8 | element 9 |
| 17 | 6.726 | 0.83 | air |  |
| 18 | 46.366 | 1.83 | 1.48749 / 70.4 | element 10 |
| 19 | -20.554 | d19 | air |  |
| 20 | 11.19 | 2.25 | 1.48749 / 70.4 | element 11 |
| 21 | 189.108 | d21 | air | asphere |
| 22 | 9.698 | 1.95 | 1.51503 / 63 | element 12 |
| 23 | 17.552 | d23 | air |  |
| 24 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1 | -5.86877E-05 | -5.58973E-07 | 3.104E-08 | -4.0968E-10 |
| 13 | -1 | -1.27419E-04 | 8.92175E-07 | -2.08332E-07 | -2.51431E-09 |
| 14 | -1 | -1.25741E-04 | 2.0324E-06 | -3.92871E-07 | 4.80844E-09 |
| 21 | -1 | 2.34097E-05 | 1.65895E-06 | -1.88728E-07 | 5.56194E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.16 | mm | 0.0166 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.051 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1 | mm | 0.051 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 32.01 | mm | 0.128 | printed | lens table of Table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1 | mm | 0.051 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
