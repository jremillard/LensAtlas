# Zoom lens, 5 elements, 5.904 to 11.498 mm, f/3.58 to 5

- lens: US7405889B2/example-5
- source: US7405889B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.904 to 11.498
- f_number: 3.58 to 5
- half_field_deg: 30.5 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 5 elements and 3 aspheric surfaces. The focal length is
5.904 to 11.498 mm at f/3.58 to 5, with a half field of 30.5 to 16.2 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5.904 | 3.58 | 30.5 | 6.46 | 7.51 | 1.2 |
| 2 | 7.997 | 4.11 | 23 | 3.68 | 9.43 | 1.19 |
| 3 | 11.498 | 5 | 16.2 | 1.3 | 12.66 | 1.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.165 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 3.318 | 1.4 | air | asphere |
| 3 | 6.53 | 1.7 | 1.84666 / 23.78 | element 2 |
| 4 | 20.319 | d4 | air |  |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.04 | 2.3 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -927.117 | 0.8 | 1.84666 / 23.78 | element 4 |
| 8 | 7.532 | 2.4 | 1.48749 / 70.23 | element 5 |
| 9 | -11.782 | d9 | air | asphere |
| 10 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.497 | -5.19094E-04 | -8.99866E-05 | 3.08269E-06 | -4.03659E-10 |
| 6 | -1.345 | 1.68161E-03 | 7.65859E-05 | -9.37869E-06 | 8.94817E-07 |
| 9 | 0 | 3.57902E-03 | 3.92389E-04 | 2.36601E-06 | 2.89859E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.904 | mm | 0.0236 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.997 | mm | 0.032 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 11.498 | mm | 0.046 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
