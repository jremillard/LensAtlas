# Zoom lens, 13 elements, 5.12 to 97.51 mm, f/2.87 to 5.88

- lens: US7990624B2/example-3
- source: US7990624B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 97.51
- f_number: 2.87 to 5.88
- half_field_deg: 37.09 to 18.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and one aspheric surface. The focal length is 5.12 to 97.51 mm at
f/2.87 to 5.88, with a half field of 37.09 to 18.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 2.87 | 37.09 | 0.7 | 20.75 | 7.85 | 4.38 | 6.48 | 1.005979 |
| 2 | 16.26 | 3.57 | 18.545 | 17.17 | 7.38 | 3.95 | 3.15 | 12.79 | 1.01144 |
| 3 | 97.51 | 5.88 | 18.545 | 33.58 | 1.99 | 1.09 | 23.66 | 5.06 | 1.020066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.094 | 1.8 | 1.8061 / 33.3 | element 1 |
| 2 | 31.683 | 6.25 | 1.497 / 81.5 | element 2 |
| 3 | -370.584 | 0.2 | air |  |
| 4 | 29.958 | 4.1 | 1.60311 / 60.6 | element 3 |
| 5 | 132.718 | d5 | air |  |
| 6 | 74.017 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 11.68 | 2.1 | air |  |
| 8 | 28.702 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 8.086 | 3.6 | air |  |
| 10 | -22.265 | 0.7 | 1.8061 / 33.3 | element 6 |
| 11 | 65.869 | 0.2 | air |  |
| 12 | 19.756 | 2.4 | 1.92286 / 18.9 | element 7 |
| 13 | -66.184 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 8.855 | 3.2 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -21.744 | 2.74 | air |  |
| 17 | 71.03 | 0.7 | 1.8061 / 33.3 | element 9 |
| 18 | 8.465 | 0.5 | air |  |
| 19 | 14.132 | 0.7 | 2.00069 / 25.5 | element 10 |
| 20 | 7.007 | 2.7 | 1.71999 / 50.2 | element 11 |
| 21 | -29.089 | 0.4 | air |  |
| 22 | -68.175 | 0.7 | 1.6968 / 55.5 | element 12 |
| 23 | 34.073 | 0.3 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | 15.607 | 1.8 | 1.58313 / 59.4 | element 13 |
| 26 | -1661.846 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.752773 | -1.16164E-04 | 4.0844E-07 | -8.49947E-08 | 2.12024E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.26 | mm | 0.065 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.45 | mm | 0.0578 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 97.51 | mm | 0.39 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.72 | mm | 0.0488 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
