# Zoom lens, 7 elements, 8.072 to 23.273 mm, f/2.87 to 5.16

- lens: US7092170B2/lens-table-1
- source: US7092170B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.072 to 23.273
- f_number: 2.87 to 5.16
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 8.072 to 23.273 mm at f/2.87 to 5.16. The
table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 8.072 | 2.87 | not given | 18.51 | 6.11 | 4.17 |
| 2 | 13.438 | 3.73 | not given | 8.96 | 12.81 | 3.4 |
| 3 | 23.273 | 5.16 | not given | 1.99 | 22.97 | 3.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.77377 / 47.17 | element 1 |
| 2 | 7.265 | 2.63 | air | asphere |
| 3 | 12.816 | 2.2 | 1.80518 / 25.42 | element 2 |
| 4 | 39.5 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 14.805 | 1.82 | 1.7433 / 49.33 | element 3, asphere |
| 7 | -42.582 | 0.08 | air | asphere |
| 8 | 5.519 | 2.52 | 1.51633 / 64.14 | element 4 |
| 9 | 16.682 | 0.65 | 1.80518 / 25.42 | element 5 |
| 10 | 4.631 | 1.25 | air |  |
| 11 | 1148.788 | 1.38 | 1.51633 / 64.14 | element 6 |
| 12 | -31.519 | d12 | air | asphere |
| 13 | 42.164 | 2.01 | 1.744 / 44.78 | element 7 |
| 14 | -33.209 | d14 | air |  |
| 15 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.694 | 3.79934E-06 | 3.02207E-12 | 4.80234E-12 | -4.18324E-11 |
| 6 | 7.272 | -5.06557E-04 | -1.23961E-05 | -1.87104E-09 | -1.87517E-08 |
| 7 | -43.291 | -2.56756E-04 | -4.98807E-06 | 7.55902E-08 | -8.45234E-09 |
| 12 | 0 | 1.68492E-04 | -2.27448E-06 | 1.41768E-06 | -6.47233E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.072 | mm | 0.0323 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 13.438 | mm | 0.0538 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 23.273 | mm | 0.0931 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
