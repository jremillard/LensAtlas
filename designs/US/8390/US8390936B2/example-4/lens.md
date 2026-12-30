# Zoom lens, 13 elements, 4.95 to 97.86 mm, f/2.85 to 5.68

- lens: US8390936B2/example-4
- source: US8390936B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.95 to 97.86
- f_number: 2.85 to 5.68
- half_field_deg: 38.04 to 2.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 13 elements and 2 aspheric surfaces. The focal length is 4.95 to 97.86 mm at
f/2.85 to 5.68, with a half field of 38.04 to 2.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.95 | 2.85 | 38.04 | 0.7 | 26.08 | 7.79 | 1.55 | 2.01 | 7.39 |
| 2 | 17.1 | 3.42 | 12.76 | 22.07 | 8.15 | 3.75 | 0.87 | 2.84 | 13.27 |
| 3 | 97.86 | 5.68 | 2.27 | 41.23 | 1.85 | 1.1 | 4.93 | 22.51 | 5.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.519 | 1.8 | 1.8061 / 33.3 | element 1 |
| 2 | 35.653 | 6.2 | 1.497 / 81.5 | element 2 |
| 3 | 5960.101 | 0.2 | air |  |
| 4 | 36.095 | 4.2 | 1.60311 / 60.6 | element 3 |
| 5 | 165.797 | d5 | air |  |
| 6 | 52.5 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 10.848 | 2.3 | air |  |
| 8 | 42.702 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 10.138 | 3.65 | air |  |
| 10 | -27.807 | 0.7 | 1.8061 / 33.3 | element 6 |
| 11 | 165.235 | 0.2 | air |  |
| 12 | 22.393 | 2.4 | 1.92286 / 18.9 | element 7 |
| 13 | -88.493 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.85 | 3.2 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -51.755 | 3.31 | air |  |
| 17 | 54.205 | 0.8 | 1.76182 / 26.5 | element 9 |
| 18 | 8.79 | 0.5 | air |  |
| 19 | 17.094 | 0.7 | 2.008 / 10.2 | element 10 |
| 20 | 12.677 | 2.7 | 1.69895 / 30.1 | element 11 |
| 21 | -49.03 | d21 | air |  |
| 22 | -32.233 | 0.7 | 1.51633 / 64.1 | element 12 |
| 23 | -104.135 | d23 | air |  |
| 24 | 17.882 | 2.5 | 1.58313 / 59.4 | element 13, asphere |
| 25 | -116.206 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.50703 | -5.55503E-05 | 2.81063E-07 | -5.68817E-08 | 2.12024E-09 |
| 24 | 0.482475 | -2.45796E-05 | 2.23972E-07 | -3.98282E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.95 | mm | 0.0198 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.05 | mm | 0.0402 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 17.1 | mm | 0.0684 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.93 | mm | 0.0637 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 97.86 | mm | 0.391 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.58 | mm | 0.0489 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
