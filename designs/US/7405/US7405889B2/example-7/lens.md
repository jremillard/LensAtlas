# Zoom lens, 6 elements, 5.902 to 11.498 mm, f/3.53 to 5

- lens: US7405889B2/example-7
- source: US7405889B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.902 to 11.498
- f_number: 3.53 to 5
- half_field_deg: 30.2 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 6 elements and 3 aspheric surfaces. The focal length is
5.902 to 11.498 mm at f/3.53 to 5, with a half field of 30.2 to 16.3 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.902 | 3.53 | 30.2 | 6.2 | 3.46 | 3.68 | 1.16 |
| 2 | 7.994 | 4.24 | 22.9 | 4.05 | 8.69 | 0.78 | 1.23 |
| 3 | 11.498 | 5 | 16.3 | 1 | 8.12 | 5.04 | 1.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -413.848 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 3.317 | 1.48 | air | asphere |
| 3 | 7.388 | 1.7 | 1.84666 / 23.78 | element 2 |
| 4 | 43.892 | d4 | air |  |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.055 | 2.19 | 1.58313 / 59.38 | element 3, asphere |
| 7 | 100 | 1.13 | 1.84666 / 23.78 | element 4 |
| 8 | 6.376 | 2.43 | 1.48749 / 70.23 | element 5 |
| 9 | -15.93 | d9 | air | asphere |
| 10 | 44.301 | 1.2 | 1.48749 / 70.23 | element 6 |
| 11 | -44.574 | d11 | air |  |
| 12 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.341 | -1.57613E-03 | -1.57295E-04 | 3.25595E-06 | 6.64658E-10 |
| 6 | -1.258 | 1.50474E-03 | 7.67463E-05 | -8.90504E-06 | 8.95276E-07 |
| 9 | 0 | 3.48874E-03 | 4.00153E-04 | 3.0742E-06 | 2.96881E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.902 | mm | 0.0236 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 7.994 | mm | 0.032 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 11.498 | mm | 0.046 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
