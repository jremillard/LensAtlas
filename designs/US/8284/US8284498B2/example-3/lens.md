# Zoom lens, 12 elements, 4.37 to 84.7 mm, f/1.85 to 2.88

- lens: US8284498B2/example-3
- source: US8284498B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.37 to 84.7
- f_number: 1.85 to 2.88
- half_field_deg: 34.49 to 2.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.37 to 84.7 mm at f/1.85
to 2.88, with a half field of 34.49 to 2.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.09 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.37 | 1.85 | 34.49 | 1 | 27.9 | 9.16 | 5.2 | 6 |
| 2 | 25.51 | 2.61 | 6.71 | 19.96 | 8.94 | 2.4 | 5.99 | 11.97 |
| 3 | 84.7 | 2.88 | 2.03 | 26.72 | 2.18 | 2.24 | 12.61 | 5.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.055 | 1.35 | 1.84666 / 23.9 | element 1 |
| 2 | 30.837 | 6.05 | 1.60311 / 60.6 | element 2 |
| 3 | -316.361 | 0.18 | air |  |
| 4 | 26.91 | 3.4 | 1.6968 / 55.5 | element 3 |
| 5 | 69.58 | d5 | air |  |
| 6 | 136.315 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 7.214 | 3.16 | air |  |
| 8 | -50.295 | 0.6 | 1.8061 / 33.3 | element 5 |
| 9 | 35.547 | 0.9 | air |  |
| 10 | -26.926 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 61.991 | 0.08 | air |  |
| 12 | 19.958 | 1.88 | 1.92286 / 18.9 | element 7 |
| 13 | -60.936 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.411 | 3.48 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -39.102 | 5.2 | air |  |
| 17 | -158.764 | 0.6 | 1.80518 / 25.4 | element 9 |
| 18 | 8.539 | 0.44 | air |  |
| 19 | 13.856 | 2.34 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -75.807 | d20 | air |  |
| 21 | 15.612 | 2.33 | 1.6968 / 55.5 | element 11 |
| 22 | -43.92 | 1 | 1.84666 / 23.9 | element 12 |
| 23 | -51.313 | d23 | air |  |
| 24 | infinity | 0.31 | 1.544 / 60 |  |
| 25 | infinity | 1 | 1.514 / 70 |  |
| 26 | infinity | 0.26 | 1.544 / 60 |  |
| 27 | infinity | 0.31 | 1.544 / 60 |  |
| 28 | infinity | 1.15 | air |  |
| 29 | infinity | 0.5 | 1.49 / 70 |  |
| 30 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -1.15201 | 2.01901E-05 | -1.58643E-07 | -9.01539E-10 |
| 19 | 4.09719 | -1.96998E-04 | -2.35577E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.22 | mm | 0.0369 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 25.51 | mm | 0.102 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.19 | mm | 0.0608 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 84.7 | mm | 0.339 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.72 | mm | 0.0424 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
