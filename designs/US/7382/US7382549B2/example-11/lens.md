# Zoom lens, 10 elements, 6.5 to 62.6 mm, f/2.8 to 3.8

- lens: US7382549B2/example-11
- source: US7382549B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 62.6
- f_number: 2.8 to 3.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and imaging system incorporating it".
It has 10 elements and 3 aspheric surfaces. The focal length is 6.5 to 62.6 mm at f/2.8 to 3.8. The
table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 2.8 | not given | 0.3 | 25.3 | 6.3 | 6.1 |
| 2 | 20.1 | 3.2 | not given | 12.4 | 9.3 | 7.2 | 9.1 |
| 3 | 62.6 | 3.8 | not given | 21 | 1.5 | 16.3 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.01 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 24.94 | 4.8 | 1.497 / 81.54 | element 2 |
| 3 | 388.81 | 0.1 | air |  |
| 4 | 26.05 | 3.1 | 1.6228 / 57.05 | element 3 |
| 5 | 92.1 | d5 | air |  |
| 6 | 53.55 | 1 | 1.834 / 37.16 | element 4 |
| 7 | 7.8 | 4.9 | air |  |
| 8 | -26.05 | 0.9 | 1.51823 / 58.9 | element 5 |
| 9 | 10.22 | 2.7 | 1.92286 / 20.88 | element 6 |
| 10 | 32.66 | d10 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 12.32 | 2 | 1.58313 / 59.46 | element 7, asphere |
| 13 | -31.63 | 0.4 | air |  |
| 14 | 5.36 | 2.2 | 1.497 / 81.54 | element 8 |
| 15 | 19.56 | 0.9 | 1.72825 / 28.46 | element 9 |
| 16 | 4.38 | d16 | air |  |
| 17 | 13.15 | 2.6 | 1.58313 / 59.46 | element 10, asphere |
| 18 | -57.84 | d18 | air | asphere |
| 19 | infinity | 0.9 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -1.198 | -2.67E-05 | -7.61E-07 | 2.49E-08 | 0 |
| 17 | 0 | -2.3E-04 | 1.15E-05 | -2.78E-07 | -1.12E-09 |
| 18 | 76.283 | -2.19E-04 | 1.16E-05 | -2.89E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 20.1 | mm | 0.0804 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 62.6 | mm | 0.25 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
