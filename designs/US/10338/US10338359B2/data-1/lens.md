# Zoom lens, 14 elements, 3.82 to 149.39 mm, f/1.65 to 4.94

- lens: US10338359B2/data-1
- source: US10338359B2
- example: Data 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.82 to 149.39
- f_number: 1.65 to 4.94
- half_field_deg: 41 to 1.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 14 elements and 4 aspheric surfaces. The focal length is 3.82 to 149.39 mm at
f/1.65 to 4.94, with a half field of 41 to 1.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d17 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.82 | 1.65 | 41 | 0.52 | 31.66 | 5.56 | 2.12 | 1.98 | 3.05 |
| 2 | 38.78 | 3 | 4.61 | 25.61 | 6.57 | 1.98 | 0.85 | 7.29 | 2.59 |
| 3 | 149.39 | 4.94 | 1.23 | 31.12 | 1.06 | 0.67 | 2.43 | 1.87 | 7.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.609 | 1.4 | 1.85478 / 24.8 | element 1 |
| 2 | 38.459 | 5.06 | 1.497 / 81.5 | element 2 |
| 3 | 290.666 | 0.15 | air |  |
| 4 | 40.05 | 3.04 | 1.59522 / 67.7 | element 3 |
| 5 | 157.406 | 0.1 | air |  |
| 6 | 32.512 | 2.52 | 1.59522 / 67.7 | element 4 |
| 7 | 68.128 | d7 | air |  |
| 8 | 62.804 | 0.65 | 2.001 / 29.1 | element 5 |
| 9 | 7.075 | 4.71 | air |  |
| 10 | -22.167 | 1.94 | 1.95906 / 17.5 | element 6 |
| 11 | -9.528 | 0.45 | 1.883 / 40.8 | element 7 |
| 12 | 32.706 | 0.12 | air |  |
| 13 | 16.243 | 1.22 | 1.92286 / 18.9 | element 8 |
| 14 | 40.881 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 10.955 | 5.37 | 1.55332 / 71.7 | element 9, asphere |
| 17 | -21.087 | d17 | air | asphere |
| 18 | 9.788 | 2.13 | 1.48749 / 70.2 | element 10 |
| 19 | 29.249 | 0.5 | 2.001 / 29.1 | element 11 |
| 20 | 7.21 | 2.46 | air |  |
| 21 | 8.973 | 3.53 | 1.55332 / 71.7 | element 12, asphere |
| 22 | -17.677 | d22 | air | asphere |
| 23 | -128.328 | 0.4 | 1.883 / 40.8 | element 13 |
| 24 | 6.353 | d24 | air |  |
| 25 | 12.655 | 2.59 | 1.66672 / 48.3 | element 14 |
| 26 | -14.832 | 2.38 | air |  |
| 27 | infinity | 2 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -0.790957 | -2.44765E-05 | 1.56884E-07 | -2.31065E-09 | -3.06071E-12 |
| 17 | 0 | 1.15112E-04 | -4.15838E-07 | -8.6058E-11 | 0 |
| 21 | -0.234811 | -4.61556E-05 | -2.127E-06 | -1.92241E-08 | 4.61138E-10 |
| 22 | 0 | -2.58984E-06 | -1.88828E-06 | 1.51967E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.82 | mm | 0.0153 | printed | lens table of Data 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.2 | mm | 0.051 | printed | lens table of Data 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 41.0 deg, position 1 | 3.2 | mm | 0.064 | printed | lens table of Data 1 in text.md |
| f_2 | focal length | position 2 | 38.78 | mm | 0.155 | printed | lens table of Data 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.2 | mm | 0.051 | printed | lens table of Data 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 3: the rounded spaces give a focal length of 148.7 mm, 0.4 % below the printed one. So it
  is not in the table of expected results.
