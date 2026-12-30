# Zoom lens, 9 elements, 6.5 to 62.6 mm, f/2.8 to 4.4

- lens: US7382549B2/example-8
- source: US7382549B2
- example: Example 8, in text.md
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
It has 9 elements and 4 aspheric surfaces. The focal length is 6.5 to 62.6 mm at f/2.8 to 4.4. The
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
- Field: image heights up to 3.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 2.8 | not given | 0.9 | 27 | 8 | 3.8 |
| 2 | 20.1 | 3.4 | not given | 17 | 9.1 | 10.3 | 7.3 |
| 3 | 62.6 | 4.4 | not given | 26.3 | 1.5 | 27.2 | 3.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.93 | 1 | 1.90366 / 31.31 | element 1 |
| 2 | 17.69 | 5.7 | 1.58313 / 59.38 | element 2 |
| 3 | -312.64 | d3 | air |  |
| 4 | -235.08 | 0.9 | 1.883 / 40.76 | element 3 |
| 5 | 9.25 | 3 | air |  |
| 6 | -21.51 | 0.9 | 1.883 / 40.76 | element 4 |
| 7 | 94.67 | 0.5 | air |  |
| 8 | 25.18 | 2 | 1.92286 / 20.88 | element 5 |
| 9 | -61.09 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 16.74 | 2.3 | 1.6935 / 53.21 | element 6, asphere |
| 12 | -27.26 | 0.2 | air | asphere |
| 13 | 5.85 | 3.1 | 1.497 / 81.54 | element 7 |
| 14 | 15.3 | 0.8 | 1.78472 / 25.68 | element 8 |
| 15 | 4.7 | d15 | air |  |
| 16 | 13.75 | 1.8 | 1.6935 / 53.21 | element 9, asphere |
| 17 | 127.03 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.519 | -8.55E-05 | -6.39E-06 | 4.07E-07 | -2.94E-09 |
| 12 | 0 | 2.03E-05 | -6.27E-06 | 4.08E-07 | -2.32E-09 |
| 16 | 0 | 6.58E-05 | -2.74E-05 | 1.36E-06 | -3.53E-08 |
| 17 | 0 | 6.45E-05 | -2.94E-05 | 1.35E-06 | -3.35E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.052 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 20.1 | mm | 0.0804 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 62.6 | mm | 0.501 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
