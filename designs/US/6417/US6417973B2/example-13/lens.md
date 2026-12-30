# Zoom lens, 8 elements, 4.495 to 12.9 mm, f/2.608 to 4.489

- lens: US6417973B2/example-13
- source: US6417973B2
- example: Example 13, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.495 to 12.9
- f_number: 2.608 to 4.489
- half_field_deg: 29.1 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
8 elements and 2 aspheric surfaces. The focal length is 4.495 to 12.9 mm at f/2.608 to 4.489, with a
half field of 29.1 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.49468 | 2.6082 | 29.1 | 14.27434 | 2.53628 | 0.92173 | 1.209979 |
| 2 | 8.69002 | 3.4008 | 16.1 | 3.90534 | 7.27318 | 1.80916 | 1.206578 |
| 3 | 12.90381 | 4.4891 | 11 | 1.5 | 14.59773 | 1.00286 | 1.209495 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.6404 | 0.7 | 1.8061 / 40.92 | element 1 |
| 2 | 5.3585 | 1.8 | air | asphere |
| 3 | -1052.2383 | 0.7 | 1.834 / 37.16 | element 2 |
| 4 | 10.1978 | 0.8 | air |  |
| 5 | 9.5874 | 1.8 | 1.84666 / 23.78 | element 3 |
| 6 | 78.2817 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 4.6302 | 2.5 | 1.8061 / 40.92 | element 4 |
| 9 | 45 | 0.7 | 1.84666 / 23.78 | element 5 |
| 10 | 4.604 | 0.5 | air |  |
| 11 | 9.9218 | 2 | 1.6935 / 53.21 | element 6, asphere |
| 12 | -10 | 0.7 | 1.834 / 37.16 | element 7 |
| 13 | -165.7669 | d13 | air |  |
| 14 | 9.9392 | 1.8 | 1.60311 / 60.64 | element 8 |
| 15 | -128.8622 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.6379E-04 | 1.7551E-05 | -1.2517E-06 |
| 11 | 0 | -2.3148E-03 | -1.0121E-04 | -1.9212E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49468 | mm | 0.018 | printed | lens table of Example 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2101 | mm | 0.006 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 8.69002 | mm | 0.0348 | printed | lens table of Example 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2101 | mm | 0.006 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 12.90381 | mm | 0.0516 | printed | lens table of Example 13 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2101 | mm | 0.00645 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
