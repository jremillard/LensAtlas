# Zoom lens, 14 elements, 5.01 to 24.22 mm, f/1.85 to 2.62

- lens: US8526117B2/example-2
- source: US8526117B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.01 to 24.22
- f_number: 1.85 to 2.62
- half_field_deg: 34.72 to 8.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 5.01 to 24.22 mm at
f/1.85 to 2.62, with a half field of 34.72 to 8.16 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.01 | 1.85 | 34.72 | 1 | 19.09 | 16.2 | 2.3 | 4.2 | 5.11 |
| 2 | 24.22 | 2.62 | 8.16 | 15.99 | 6.26 | 6.25 | 10.08 | 7.46 | 1.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.363 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 26.876 | 5.48 | 1.51633 / 64.1 | element 2 |
| 3 | 373.456 | 0.15 | air |  |
| 4 | 28.35 | 3.36 | 1.804 / 46.6 | element 3 |
| 5 | 113.03 | d5 | air |  |
| 6 | 75.075 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 8.266 | 3.32 | air |  |
| 8 | -355.074 | 0.9 | 1.83481 / 42.7 | element 5 |
| 9 | 23.046 | 1.99 | air |  |
| 10 | -20.217 | 0.8 | 1.83481 / 42.7 | element 6 |
| 11 | -80.125 | 0.15 | air |  |
| 12 | 30.788 | 2.37 | 1.94595 / 18 | element 7 |
| 13 | -72.122 | d13 | air |  |
| 14 | 14 | d14 | air | stop |
| 15 | 11.494 | 3.76 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -52.395 | 2.63 | air | asphere |
| 17 | 31.034 | 0.8 | 1.84666 / 23.8 | element 9 |
| 18 | 9.854 | 0.43 | air |  |
| 19 | 12.493 | 3.37 | 1.48749 / 70.2 | element 10 |
| 20 | -19.215 | d20 | air |  |
| 21 | -22.257 | 1.19 | 1.84666 / 23.8 | element 11 |
| 22 | -10.479 | 0.7 | 1.58313 / 59.4 | element 12 |
| 23 | 24.967 | d23 | air | asphere |
| 24 | 20.603 | 3.09 | 1.713 / 53.9 | element 13 |
| 25 | -11.529 | 0.8 | 1.94595 / 18 | element 14 |
| 26 | -26.77 | d26 | air |  |
| 27 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.0703409 | -4.17196E-05 | 1.25612E-07 | 1.28813E-10 |
| 16 | 0 | 8.5025E-05 | 1.35345E-07 | 0 |
| 23 | 0 | 5.64705E-05 | -3.00301E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.37 | mm | 0.0335 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 24.22 | mm | 0.0969 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.11 | mm | 0.0204 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The third printed position (47.75 mm) is left out: its spaces do not add up to those of the other
  two, and the space after surface 26 (2.68) repeats that after surface 13. The printed back focus
  wants 4.93 there.
