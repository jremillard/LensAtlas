# Zoom lens, 9 elements, 18.60 to 53.00 mm, f/3.4 to 5.8

- lens: US7253966B2/table-3
- source: US7253966B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.60 to 53.00
- f_number: 3.4 to 5.8
- half_field_deg: 38.6 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 18.60 to 53.00 mm at f/3.4 to 5.8, with a half field of 38.6
to 15.1 degrees. The table gives 2 positions.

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
| 1 | 18.60 | 3.4 | 38.6 | 40.43 | 37.405899 |
| 2 | 53.00 | 5.8 | 15.1 | 5.8 | 74.21013 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 417.869 | 3.06 | 1.64769 / 33.8 | element 1 |
| 2 | -417.869 | 0.3 | air |  |
| 3 | 52.769 | 1.2 | 1.713 / 53.9 | element 2 |
| 4 | 16.014 | 6.1 | air |  |
| 5 | 40.377 | 1 | 1.78964 / 44.6 | element 3 |
| 6 | 17.579 | 3.48 | air |  |
| 7 | 33.22 | 3.68 | 1.80094 / 25.5 | element 4 |
| 8 | 129.96 | 0.2 | air |  |
| 9 | 58.685 | 1.9 | 1.52538 / 56.3 | element 5 |
| 10 | 58.914 | d10 | air | asphere |
| 11 | infinity | 0.6 | air | stop |
| 12 | 33.947 | 2.31 | 1.60311 / 60.7 | element 6 |
| 13 | -150.945 | 0.28 | air |  |
| 14 | 20.221 | 4.58 | 1.53005 / 65.2 | element 7 |
| 15 | 3654.436 | 1.53 | air |  |
| 16 | -54.618 | 6 | 1.6727 / 32.1 | element 8 |
| 17 | 16.779 | 1.13 | air |  |
| 18 | 44.964 | 5.3 | 1.51742 / 52.4 | element 9 |
| 19 | -25.303 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.9175e-05 | -3.6407e-08 | -7.0866e-10 | 5.5257e-12 | -1.9195e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.60 | mm | 0.0744 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 53.00 | mm | 0.212 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.4 | mm | 0.15 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.18 | mm | 0.297 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.6 in front of its surface 11. It is surface 11 here, so
  the later surfaces have a number that is higher by one than in the patent.
