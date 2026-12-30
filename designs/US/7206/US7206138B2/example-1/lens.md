# Zoom lens, 7 elements, 5.96 to 17.2 mm, f/2.95 to 5.12

- lens: US7206138B2/example-1
- source: US7206138B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.96 to 17.2
- f_number: 2.95 to 5.12
- half_field_deg: 30.4 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 7 elements and 3 aspheric surfaces. The focal length is 5.96 to 17.2
mm at f/2.95 to 5.12, with a half field of 30.4 to 10.8 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.96 | 2.95 | 30.4 | 17.21 | 4.16 | 2.97 |
| 2 | 10.11 | 3.77 | 18.15 | 7.82 | 8.62 | 3.01 |
| 3 | 17.2 | 5.12 | 10.8 | 1.99 | 15.98 | 3.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.592 | 1 | 1.8044 / 39.59 | element 1 |
| 2 | 7.204 | 2.7 | air |  |
| 3 | -60.57 | 0.95 | 1.741 / 52.64 | element 2 |
| 4 | 18.46 | 0.15 | air |  |
| 5 | 11.096 | 2.56 | 1.76182 / 26.52 | element 3 |
| 6 | 74.31 | d6 | air |  |
| 7 | infinity | 0.65 | air | stop |
| 8 | 16.5505 | 2.99 | 1.58313 / 59.46 | element 4, asphere |
| 9 | -13.6253 | 0.15 | air | asphere |
| 10 | 6.991 | 2.81 | 1.7859 / 44.2 | element 5 |
| 11 | -10.484 | 0.8 | 1.71736 / 29.52 | element 6 |
| 12 | 3.968 | d12 | air |  |
| 13 | -124.776 | 2.19 | 1.52542 / 55.78 | element 7 |
| 14 | -9.2341 | d14 | air | asphere |
| 15 | infinity | 0.79 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.78 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 7 | -6.91E-04 | -2.17E-05 | -1.16E-06 |
| 9 | -1.1993 | -3.21E-04 | -1.74E-05 | -5.19E-07 |
| 14 | 0 | 4.17E-04 | -1.2E-05 | 3.33E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.96 | mm | 0.0238 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.11 | mm | 0.0404 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.2 | mm | 0.0688 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
