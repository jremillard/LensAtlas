# Zoom lens, 9 elements, 6.5 to 62.6 mm, f/2.8 to 4.4

- lens: US7382549B2/example-2
- source: US7382549B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 62.6
- f_number: 2.8 to 4.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and imaging system incorporating it".
It has 9 elements and 3 aspheric surfaces. The focal length is 6.5 to 62.6 mm at f/2.8 to 4.4. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 2.8 | not given | 0.8 | 29.6 | 10.2 | 3.4 |
| 2 | 20.1 | 3.3 | not given | 13.6 | 8.9 | 11.1 | 9.4 |
| 3 | 62.6 | 4.4 | not given | 23.2 | 1.5 | 28.1 | 6.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.41 | 1 | 1.90366 / 31.31 | element 1 |
| 2 | 16.58 | 4.6 | 1.58313 / 59.38 | element 2 |
| 3 | -195.75 | d3 | air |  |
| 4 | -75.95 | 0.9 | 1.883 / 40.76 | element 3 |
| 5 | 15.49 | 2.7 | air |  |
| 6 | -17.31 | 0.9 | 1.883 / 40.76 | element 4 |
| 7 | 20.77 | 0.7 | air |  |
| 8 | 24.96 | 2.4 | 1.92286 / 20.88 | element 5 |
| 9 | -39.4 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 15.77 | 2.4 | 1.6935 / 53.21 | element 6, asphere |
| 12 | -28.03 | 0.3 | air |  |
| 13 | 6.46 | 2.8 | 1.497 / 81.54 | element 7 |
| 14 | 19.27 | 0.8 | 1.78472 / 25.68 | element 8 |
| 15 | 5.47 | d15 | air |  |
| 16 | 40.61 | 1.9 | 1.6935 / 53.21 | element 9, asphere |
| 17 | -29.25 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.519 | -9.82E-05 | -4.32E-07 | 1.54E-08 | -3.64E-10 |
| 16 | 0 | -6.23E-04 | -2.49E-06 | -5.58E-07 | -1.52E-08 |
| 17 | 0 | -6.63E-04 | 3.78E-06 | -8.83E-07 | 4.5E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 20.1 | mm | 0.0804 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 62.6 | mm | 0.25 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
