# Zoom lens, 9 elements, 18.50 to 53.30 mm, f/3.5 to 5.8

- lens: US7253966B2/table-1
- source: US7253966B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.50 to 53.30
- f_number: 3.5 to 5.8
- half_field_deg: 38.7 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 18.50 to 53.30 mm at f/3.5 to 5.8, with a half field of 38.7
to 15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d19 |
|---|---|---|---|---|---|
| 1 | 18.50 | 3.5 | 38.7 | 38.23 | 37.424438 |
| 2 | 53.30 | 5.8 | 15 | 2.03 | 74.179802 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 509.738 | 3.06 | 1.62004 / 36.3 | element 1 |
| 2 | -509.738 | 0.1 | air |  |
| 3 | 47.626 | 1.2 | 1.713 / 53.9 | element 2 |
| 4 | 16.299 | 7.36 | air |  |
| 5 | 57.087 | 1 | 1.6968 / 55.5 | element 3 |
| 6 | 18.5 | 3.63 | air |  |
| 7 | 39.626 | 4.04 | 1.69895 / 30.1 | element 4 |
| 8 | -497.937 | 0.2 | air |  |
| 9 | 71.551 | 1.9 | 1.52538 / 56.3 | element 5 |
| 10 | 58.318 | d10 | air | asphere |
| 11 | infinity | 0.6 | air | stop |
| 12 | 36.551 | 2.15 | 1.58913 / 61.2 | element 6 |
| 13 | -167.832 | 0.1 | air |  |
| 14 | 22.262 | 6.27 | 1.51633 / 64.1 | element 7 |
| 15 | -238.944 | 1.78 | air |  |
| 16 | -38.429 | 6 | 1.6727 / 32.1 | element 8 |
| 17 | 18.321 | 0.8 | air |  |
| 18 | 36.503 | 5.3 | 1.51742 / 52.4 | element 9 |
| 19 | -21.62 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.7724e-05 | -4.0939e-09 | -8.4597e-10 | 4.8128e-12 | -1.3019e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.50 | mm | 0.074 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 53.30 | mm | 0.213 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.42 | mm | 0.15 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.16 | mm | 0.297 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.6 in front of its surface 11. It is surface 11 here, so
  the later surfaces have a number that is higher by one than in the patent.
