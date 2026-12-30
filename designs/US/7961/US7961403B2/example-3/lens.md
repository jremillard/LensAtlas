# Zoom lens, 13 elements, 5.15 to 40.03 mm, f/2.87 to 4.74

- lens: US7961403B2/example-3
- source: US7961403B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.15 to 40.03
- f_number: 2.87 to 4.74
- half_field_deg: 36.89 to 5.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and one aspheric surface. The focal length is 5.15 to 40.03
mm at f/2.87 to 4.74, with a half field of 36.89 to 5.51 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 36.89 | 0.9 | 24.19 | 11.1 | 6 | 9.66 |
| 2 | 20.12 | 4.33 | 10.87 | 18.38 | 8.52 | 2.55 | 13.74 | 15.68 |
| 3 | 98.07 | 5.63 | 2.26 | 36.34 | 1.7 | 0.9 | 27.11 | 7.08 |
| 4 | 7.1 | 3.19 | 28.58 | 2.98 | 17.48 | 8.92 | 8.75 | 10.59 |
| 5 | 40.03 | 4.74 | 5.51 | 28.34 | 4.76 | 0.9 | 15.53 | 17.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.274 | 2 | 1.8061 / 33.3 | element 1 |
| 2 | 32.475 | 6.2 | 1.497 / 81.5 | element 2 |
| 3 | -431.509 | 0.2 | air |  |
| 4 | 33.415 | 3.6 | 1.6968 / 55.5 | element 3 |
| 5 | 180.027 | d5 | air |  |
| 6 | 64.172 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 11.733 | 1.9 | air |  |
| 8 | 29.308 | 0.85 | 1.83481 / 42.7 | element 5 |
| 9 | 9.447 | 3.3 | air |  |
| 10 | -36.24 | 0.8 | 1.834 / 37.2 | element 6 |
| 11 | 57.884 | 0.2 | air |  |
| 12 | 19.186 | 2.25 | 1.92286 / 18.9 | element 7 |
| 13 | -416.054 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 12.148 | 3 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 847.526 | 3 | air |  |
| 17 | 63.798 | 0.9 | 1.64769 / 33.8 | element 9 |
| 18 | 14.183 | 0.5 | air |  |
| 19 | 27.624 | 0.7 | 2.0033 / 28.3 | element 10 |
| 20 | 8.242 | 2.4 | 1.744 / 44.8 | element 11 |
| 21 | -47.263 | d21 | air |  |
| 22 | 20.094 | 2.7 | 1.7725 / 49.6 | element 12 |
| 23 | -15.105 | 0.6 | 1.8061 / 33.3 | element 13 |
| 24 | 286.339 | d24 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 1.62671 | -1.65451E-04 | -1.30791E-06 | -2.64512E-08 | -5.84379E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.82 | mm | 0.0433 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 20.12 | mm | 0.0805 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.84 | mm | 0.0674 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 98.07 | mm | 0.392 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.24 | mm | 0.049 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 7.1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 11.75 | mm | 0.047 | printed | lens table of Example 3 in text.md |
| f_5 | focal length | position 5 | 40.03 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 18.46 | mm | 0.0738 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
