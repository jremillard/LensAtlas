# Zoom lens, 5 elements, 5.936 to 22.985 mm, f/2.78 to 5.61

- lens: US7002755B2/example-17
- source: US7002755B2
- example: Example 17, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.936 to 22.985
- f_number: 2.78 to 5.61
- half_field_deg: 32.7 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 5 elements and 3 aspheric surfaces. The focal length is 5.936 to 22.985 mm at
f/2.78 to 5.61, with a half field of 32.7 to 8.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.936 | 2.78 | 32.7 | 21.73 | 9.91 |
| 2 | 11.588 | 3.71 | 17.4 | 8.89 | 15.14 |
| 3 | 22.985 | 5.61 | 8.9 | 2.2 | 25.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.76 | 1.2 | 1.788 / 47.37 | element 1 |
| 2 | 5.628 | 3.64 | air | asphere |
| 3 | 10.133 | 2.2 | 1.84666 / 23.78 | element 2 |
| 4 | 15.141 | d4 | air |  |
| 5 | infinity | -0.95 | air | stop |
| 6 | 5.632 | 3.3 | 1.58313 / 59.38 | element 3, asphere |
| 7 | 6.219 | 0.8 | 1.84666 / 23.78 | element 4 |
| 8 | 4 | 3.45 | 1.51633 / 64.14 | element 5 |
| 9 | -45.099 | d9 | air | asphere |
| 10 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.361 | -9.89818E-05 | -3.06132E-11 | -1.51826E-07 | 2.278E-12 |
| 6 | -1.662 | 9.33564E-04 | 5.03483E-07 | 1.84834E-07 | 4.02667E-10 |
| 9 | 0 | 7.83696E-04 | 2.51279E-05 | -3.63478E-08 | 1.1958E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.936 | mm | 0.0237 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 11.588 | mm | 0.0464 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 22.985 | mm | 0.0919 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
