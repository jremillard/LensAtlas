# Zoom lens, 8 elements, 6.69 to 64.4 mm, f/2.9 to 4.9

- lens: US7430079B2/example-1
- source: US7430079B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.69 to 64.4
- f_number: 2.9 to 4.9
- half_field_deg: 34.72 to 3.295
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system using the same".
It has 8 elements and 10 aspheric surfaces. The focal length is 6.69 to 64.4 mm at f/2.9 to 4.9. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.69 | 2.9 | 34.72 | 0.5 | 19.85 | 2.49 | 8.33 |
| 2 | 22.01 | 3.95 | 9.49 | 10.61 | 7.04 | 4.61 | 10.77 |
| 3 | 64.4 | 4.9 | 3.295 | 14.68 | 1 | 26.53 | 2.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.441 | 1 | 2.0017 / 20.64 | element 1 |
| 2 | 17.392 | 3.95 | 1.76802 / 49.24 | element 2 |
| 3 | -99.096 | d3 | air | asphere |
| 4 | -191.773 | 1 | 1.883 / 40.76 | element 3, asphere |
| 5 | 9.192 | 2.5 | air | asphere |
| 6 | -22.216 | 0.8 | 1.883 / 40.76 | element 4, asphere |
| 7 | 15.409 | 2.25 | 2.0017 / 20.64 | element 5 |
| 8 | -56.881 | d8 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 5.818 | 3.2 | 1.497 / 81.54 | element 6, asphere |
| 11 | -34.734 | 0.1 | air | asphere |
| 12 | 7.753 | 1.62 | 1.84666 / 23.78 | element 7, asphere |
| 13 | 4.527 | d13 | air | asphere |
| 14 | 13.155 | 2.2 | 1.497 / 81.54 | element 8, asphere |
| 15 | -156.816 | d15 | air | asphere |
| 16 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.63459E-06 | -1.18044E-09 | -1.70586E-11 | 0 |
| 4 | 0 | -1.54983E-04 | -8.6519E-07 | 2.35494E-08 | 0 |
| 5 | 0 | 2.96564E-05 | 3.83241E-06 | -2.66946E-08 | 0 |
| 6 | 0 | 2.13456E-04 | 4.91618E-06 | -1.6631E-08 | 0 |
| 10 | -0.527 | -1.39959E-04 | -6.45759E-06 | 2.84186E-07 | -1.67153E-08 |
| 11 | 3.946 | -9.31231E-05 | -3.47217E-06 | 1.91271E-07 | -1.20338E-08 |
| 12 | 0 | -1.91512E-04 | -9.96001E-07 | 1.03747E-09 | 0 |
| 13 | 0 | -7.69643E-05 | -5.20371E-09 | 1.75203E-09 | 0 |
| 14 | 0.283 | -3.44497E-05 | -1.44842E-06 | -7.76251E-08 | -1.04632E-09 |
| 15 | 0 | 5.01569E-05 | 5.86547E-08 | -3.10515E-07 | 4.71891E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.69 | mm | 0.0268 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 22.01 | mm | 0.088 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 64.4 | mm | 0.258 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
