# Zoom lens, 12 elements, 4.37 to 51.42 mm, f/1.85 to 2.88

- lens: US8284498B2/example-2
- source: US8284498B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.37 to 51.42
- f_number: 1.85 to 2.88
- half_field_deg: 34.49 to 3.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.37 to 51.42 mm at
f/1.85 to 2.88, with a half field of 34.49 to 3.34 degrees. The table gives 3 positions.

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
| 1 | 4.37 | 1.85 | 34.49 | 0.94 | 26.18 | 6.38 | 3.5 | 5.63 |
| 2 | 21 | 2.61 | 8.13 | 18.37 | 8.75 | 2.43 | 3.56 | 9.52 |
| 3 | 51.42 | 2.88 | 3.34 | 24.59 | 2.53 | 2.24 | 6.11 | 7.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.332 | 1.35 | 1.84666 / 23.9 | element 1 |
| 2 | 30.014 | 5.95 | 1.60311 / 60.6 | element 2 |
| 3 | -346.123 | 0.18 | air |  |
| 4 | 26.455 | 3.41 | 1.6968 / 55.5 | element 3 |
| 5 | 73.102 | d5 | air |  |
| 6 | 111.783 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 7.319 | 3.18 | air |  |
| 8 | -40.681 | 0.6 | 1.8061 / 33.3 | element 5 |
| 9 | 32.642 | 1.21 | air |  |
| 10 | -24.8 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 233.561 | 0.1 | air |  |
| 12 | 23.74 | 1.93 | 1.92286 / 18.9 | element 7 |
| 13 | -44.341 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.606 | 3.09 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -108.88 | 4.17 | air |  |
| 17 | 40.285 | 0.6 | 1.80518 / 25.4 | element 9 |
| 18 | 8.806 | 0.61 | air |  |
| 19 | 17.286 | 2.1 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -122.311 | d20 | air |  |
| 21 | 12.947 | 3.06 | 1.6968 / 55.5 | element 11 |
| 22 | -23.084 | 1 | 1.84666 / 23.9 | element 12 |
| 23 | -168.951 | d23 | air |  |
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
| 15 | -0.827323 | 5.43055E-06 | 1.08902E-07 | -9.01539E-10 |
| 19 | -0.221028 | -3.76064E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.85 | mm | 0.0354 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 21 | mm | 0.084 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.74 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 51.42 | mm | 0.206 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.38 | mm | 0.0415 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
