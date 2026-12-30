# Zoom lens, 10 elements, 7.964 to 38.463 mm, f/2.81 to 4.3

- lens: US7283310B2/example-5
- source: US7283310B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.964 to 38.463
- f_number: 2.81 to 4.3
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 10 elements and 3 aspheric surfaces. The focal length is 7.964 to 38.463 mm at f/2.81 to 4.3,
with a half field of 5 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.964 | 2.81 | 5 | 0.8 | 19.1 | 7.64 | 2.18 |
| 2 | 17.453 | 3.33 | not given | 11.18 | 7.68 | 9.77 | 4.37 |
| 3 | 38.463 | 4.3 | not given | 20.49 | 1.8 | 17.57 | 2.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.302 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 19.902 | 3.6 | 1.717 / 47.92 | element 2 |
| 3 | -10505.082 | d3 | air |  |
| 4 | 197.422 | 0.85 | 1.816 / 46.62 | element 3 |
| 5 | 8.612 | 2 | air |  |
| 6 | 65.254 | 0.8 | 1.90366 / 31.31 | element 4 |
| 7 | 13.669 | 0.8 | air |  |
| 8 | 12.087 | 2.2 | 1.92286 / 20.88 | element 5 |
| 9 | 43.061 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 10.627 | 2.3 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -33.162 | 0.1 | air | asphere |
| 13 | 5.8 | 2.5 | 1.497 / 81.54 | element 7 |
| 14 | 11.64 | 0.01 | 1.56384 / 60.67 | element 8 |
| 15 | 11.64 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.35 | d16 | air |  |
| 17 | 12.332 | 2.3 | 1.52542 / 55.78 | element 10, asphere |
| 18 | -260808 | d18 | air |  |
| 19 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.806 | -1.99973E-09 | 1.19364E-08 | -3.01523E-08 | 0 |
| 12 | -22.194 | -1.02289E-11 | 1.12572E-08 | -1.88817E-09 | 0 |
| 17 | 0 | -4.79706E-13 | 8.43506E-14 | -2.26626E-12 | 1.27028E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.964 | mm | 0.0319 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 17.453 | mm | 0.0698 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 38.463 | mm | 0.154 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
