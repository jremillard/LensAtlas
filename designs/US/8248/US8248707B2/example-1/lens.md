# Zoom lens, 11 elements, 4.8 to 95 mm, f/1.65 to 3.5

- lens: US8248707B2/example-1
- source: US8248707B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 95
- f_number: 1.65 to 3.5
- half_field_deg: 33.7 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.8 to 95 mm at f/1.65 to
3.5, with a half field of 33.7 to 1.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 1.65 | 33.7 | 0.8 | 27.17 | 9.89 | 6.5 |
| 2 | 28.91 | 3.06 | 5.9 | 20.27 | 7.7 | 4.24 | 12.15 |
| 3 | 95 | 3.5 | 1.8 | 26.42 | 1.55 | 14.3 | 2.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.534 | 1.6 | 1.84666 / 23.9 | element 1 |
| 2 | 27.639 | 6.7 | 1.6968 / 55.5 | element 2 |
| 3 | infinity | 0.17 | air |  |
| 4 | 26.864 | 3.4 | 1.804 / 46.6 | element 3 |
| 5 | 66.684 | d5 | air |  |
| 6 | 77.463 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 6.76 | 1.95 | air |  |
| 8 | 20.424 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 12.026 | 1.84 | air |  |
| 10 | -22.172 | 0.6 | 1.7725 / 49.6 | element 6 |
| 11 | 40.052 | 0.3 | air |  |
| 12 | 16.128 | 1.7 | 1.94595 / 18 | element 7 |
| 13 | 217.453 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 10.543 | 4.5 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -22.615 | 0.5 | air | asphere |
| 17 | 26.128 | 0.8 | 1.80518 / 25.4 | element 9 |
| 18 | 10.802 | d18 | air |  |
| 19 | 18.581 | 3.5 | 1.51823 / 58.9 | element 10 |
| 20 | -8.372 | 0.6 | 1.80518 / 25.4 | element 11 |
| 21 | -14.422 | d21 | air |  |
| 22 | infinity | 2.25 | 1.51633 / 64.1 |  |
| 23 | infinity | 3.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 |
|---|---|---|---|---|---|
| 15 | -0.971802 | -1.41237E-05 | 1.68899E-06 | 1.13104E-08 | -3.93385E-10 |
| 16 | -11.3015 | -1.30222E-06 | 4.58682E-06 | -4.97281E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.36 | mm | 0.0454 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 28.91 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.01 | mm | 0.068 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 95 | mm | 0.38 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.96 | mm | 0.0475 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
