# Zoom lens, 10 elements, 6.077 to 25.44 mm, f/2.88 to 4.73

- lens: US7333274B2/example-4
- source: US7333274B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.077 to 25.44
- f_number: 2.88 to 4.73
- half_field_deg: 37.98 to 9.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image taking apparatus equipped with a zoom
lens system". It has 10 elements and 4 aspheric surfaces. The focal length is 6.077 to 25.44 mm at
f/2.88 to 4.73, with a half field of 37.98 to 9.77 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.077 | 2.88 | 37.98 | 0.8 | 16.77 | 5.86 | 2.85 |
| 2 | 12.125 | 3.81 | 20.01 | 7.58 | 8.74 | 11.58 | 2 |
| 3 | 25.44 | 4.73 | 9.77 | 17.47 | 2.72 | 16.79 | 2.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.079 | 1 | 1.92286 / 20.88 | element 1 |
| 2 | 22.683 | 0.01 | 1.56384 / 60.67 | element 2 |
| 3 | 22.683 | 3.3 | 1.83481 / 42.71 | element 3 |
| 4 | 105.363 | d4 | air |  |
| 5 | 41.865 | 0.9 | 2.0033 / 28.27 | element 4 |
| 6 | 7.769 | 3.31 | air |  |
| 7 | -17.113 | 0.85 | 1.83481 / 42.71 | element 5 |
| 8 | 25.611 | 0.82 | air |  |
| 9 | 19.784 | 2.2 | 1.92286 / 20.88 | element 6 |
| 10 | -39.912 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 7.079 | 2 | 1.58313 / 59.46 | element 7, asphere |
| 13 | -52.845 | 0.2 | air | asphere |
| 14 | 8.26 | 2.3 | 1.48749 / 70.23 | element 8 |
| 15 | -59.428 | 0.21 | air |  |
| 16 | 12.089 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 4.05 | d17 | air |  |
| 18 | -35.202 | 2.3 | 1.58313 / 59.46 | element 10, asphere |
| 19 | -8.936 | d19 | air | asphere |
| 20 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.184 | -2.68124E-04 | 1.18191E-05 | -6.84159E-07 | 3.411E-08 |
| 13 | 54.834 | 3.00332E-04 | 1.32075E-05 | -4.529E-07 | 3.024E-08 |
| 18 | 0 | -1.83055E-04 | 2.3018E-06 | 4.11592E-08 | 0 |
| 19 | 0 | 1.93838E-04 | -2.54879E-06 | 8.28627E-08 | 7.543E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.077 | mm | 0.0243 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.125 | mm | 0.0485 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 25.44 | mm | 0.102 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
