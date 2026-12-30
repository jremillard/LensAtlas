# Zoom lens, 5 elements, 5.943 to 11.468 mm, f/3.7 to 5

- lens: US7002755B2/example-16
- source: US7002755B2
- example: Example 16, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.943 to 11.468
- f_number: 3.7 to 5
- half_field_deg: 32.5 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 5 elements and 2 aspheric surfaces. The focal length is 5.943 to 11.468 mm at
f/3.7 to 5, with a half field of 32.5 to 17.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 5.943 | 3.7 | 32.5 | 7.41 | 7.75 |
| 2 | 8.19 | 4.23 | 24.3 | 3.96 | 9.51 |
| 3 | 11.468 | 5 | 17.6 | 1.35 | 12.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.168 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 3.625 | 1.71 | air | asphere |
| 3 | 5.714 | 1.68 | 1.7552 / 27.51 | element 2 |
| 4 | 10.18 | d4 | air |  |
| 5 | infinity | -0.35 | air | stop |
| 6 | 3.233 | 1.43 | 1.58313 / 59.38 | element 3, asphere |
| 7 | 6.623 | 0.8 | 1.80809 / 22.76 | element 4 |
| 8 | 3.386 | 0.44 | air |  |
| 9 | 11.388 | 1.55 | 1.618 / 63.33 | element 5 |
| 10 | -6.894 | d10 | air |  |
| 11 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.6 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.465 | -3.25794E-11 | 3.11677E-13 | 8.29472E-07 |
| 6 | -0.64 | -2.72851E-07 | 6.13668E-06 | 5.7305E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.943 | mm | 0.0238 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 8.19 | mm | 0.0328 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 11.468 | mm | 0.0459 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
