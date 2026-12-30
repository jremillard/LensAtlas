# Zoom lens, 11 elements, 4.8 to 94.39 mm, f/1.65 to 3.5

- lens: US8248707B2/example-3
- source: US8248707B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 94.39
- f_number: 1.65 to 3.5
- half_field_deg: 33.7 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.8 to 94.39 mm at f/1.65
to 3.5, with a half field of 33.7 to 1.8 degrees. The table gives 3 positions.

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
| 1 | 4.8 | 1.65 | 33.7 | 0.72 | 28.36 | 9.6 | 7.1 |
| 2 | 28.88 | 3.06 | 5.9 | 20.81 | 8.27 | 4.43 | 12.26 |
| 3 | 94.39 | 3.5 | 1.8 | 27.15 | 1.92 | 14.69 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.263 | 1.6 | 1.84666 / 23.9 | element 1 |
| 2 | 27.111 | 6.29 | 1.6968 / 55.5 | element 2 |
| 3 | 1525.195 | 0.17 | air |  |
| 4 | 26.708 | 3.23 | 1.804 / 46.6 | element 3 |
| 5 | 64.501 | d5 | air |  |
| 6 | 56.421 | 0.2 | 1.883 / 40.8 | element 4 |
| 7 | 6.623 | 1.93 | air |  |
| 8 | 17.756 | 0.2 | 1.7725 / 49.6 | element 5 |
| 9 | 10.773 | 1.91 | air |  |
| 10 | -24.802 | 0.2 | 1.804 / 46.6 | element 6 |
| 11 | 51.245 | 0.49 | air |  |
| 12 | 15.233 | 1.73 | 1.94595 / 18 | element 7 |
| 13 | 107.928 | d13 | air |  |
| 14 | infinity | 1.3 | air | stop |
| 15 | 11.183 | 4.2 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -32.677 | 0.5 | air | asphere |
| 17 | 16.253 | 0.8 | 1.84666 / 23.9 | element 9 |
| 18 | 9.646 | d18 | air |  |
| 19 | 19.178 | 3.25 | 1.51633 / 64.1 | element 10 |
| 20 | -9.105 | 0.6 | 1.84666 / 23.9 | element 11 |
| 21 | -14.556 | d21 | air |  |
| 22 | infinity | 2.25 | 1.51633 / 64.1 |  |
| 23 | infinity | 3.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 |
|---|---|---|---|---|---|
| 15 | -0.860027 | 2.12921E-06 | 2.72892E-06 | 4.5789E-09 | -5.94387E-10 |
| 16 | -21.5573 | 1.46828E-05 | 6.62351E-06 | -8.38539E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.37 | mm | 0.0495 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 28.88 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.53 | mm | 0.0701 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 94.39 | mm | 0.378 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.27 | mm | 0.0472 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
