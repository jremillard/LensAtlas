# Zoom lens, 14 elements, 5.12 to 97.98 mm, f/2.87 to 5.8

- lens: US7990624B2/example-6
- source: US7990624B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 97.98
- f_number: 2.87 to 5.8
- half_field_deg: 37.12 to 18.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 5.12 to 97.98 mm at
f/2.87 to 5.8, with a half field of 37.12 to 18.56 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d24 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 2.87 | 37.12 | 0.7 | 24.03 | 8.72 | 4.18 | 7.61 | 0.997658 |
| 2 | 17.06 | 3.55 | 18.56 | 20.61 | 7.55 | 4.68 | 3.24 | 14.18 | 0.993667 |
| 3 | 97.98 | 5.8 | 18.56 | 39.9 | 1.13 | 2.03 | 27.3 | 5.93 | 0.984315 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.147 | 1.8 | 1.8061 / 33.3 | element 1 |
| 2 | 35.11 | 6.3 | 1.497 / 81.5 | element 2 |
| 3 | -1895.867 | 0.2 | air |  |
| 4 | 35.096 | 4.2 | 1.60311 / 60.6 | element 3 |
| 5 | 174.495 | d5 | air |  |
| 6 | 52.397 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 11.15 | 2.1 | air |  |
| 8 | 30.45 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 9.11 | 3.6 | air |  |
| 10 | -26.688 | 0.7 | 1.8061 / 33.3 | element 6 |
| 11 | 79.207 | 0.2 | air |  |
| 12 | 20.565 | 2.3 | 1.92286 / 18.9 | element 7 |
| 13 | -94.03 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.132 | 3.2 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -57.516 | 3.01 | air | asphere |
| 17 | 26.728 | 0.8 | 1.8061 / 33.3 | element 9 |
| 18 | 10.549 | 0.5 | air |  |
| 19 | 19.583 | 0.7 | 2.0033 / 28.3 | element 10 |
| 20 | 7.632 | 2.7 | 1.71999 / 50.2 | element 11 |
| 21 | -36.695 | 0.5 | air |  |
| 22 | -271.272 | 0.7 | 1.58313 / 59.4 | element 12 |
| 23 | 56.38 | 0.3 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | 20.173 | 2.4 | 1.7725 / 49.6 | element 13, asphere |
| 26 | -23.872 | 0.6 | 1.834 / 37.2 | element 14 |
| 27 | 124.132 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.604956 | -6.13122E-05 | 7.43105E-07 | -6.93878E-08 | 2.12024E-09 |
| 16 | -1.57825 | -1.1707E-05 | 2.31644E-07 | -9.19245E-10 | 0 |
| 25 | 0.0570981 | -2.84712E-06 | 3.2863E-07 | -6.43908E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 17.06 | mm | 0.0682 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.83 | mm | 0.0633 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 97.98 | mm | 0.392 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.59 | mm | 0.049 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
