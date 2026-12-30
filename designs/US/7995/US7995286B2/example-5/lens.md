# Zoom lens, 10 elements, 5.13 to 49.41 mm, f/3.6 to 4.89

- lens: US7995286B2/example-5
- source: US7995286B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 49.41
- f_number: 3.6 to 4.89
- half_field_deg: 35.67 to 17.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 4 aspheric surfaces. The focal length is 5.13 to 49.41
mm at f/3.6 to 4.89, with a half field of 35.67 to 17.84 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.6 | 35.67 | 0.65 | 15.21 | 4.24 | 5.44 |
| 2 | 6.02 | 3.84 | 35.67 | 0.8 | 12.49 | 4.6 | 6.2 |
| 3 | 6.67 | 4.17 | 17.835 | 0.19 | 11.17 | 6.36 | 6.33 |
| 4 | 22.36 | 4.78 | 8.9175 | 13.92 | 3.6 | 6.36 | 9.36 |
| 5 | 49.41 | 4.89 | 17.835 | 19.81 | 0.58 | 11.71 | 4.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.72 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 22.378 | 2.8 | 1.48749 / 70.2 | element 2 |
| 3 | -2413.968 | 0.15 | air |  |
| 4 | 22.14 | 2.05 | 1.6968 / 55.5 | element 3 |
| 5 | 83.533 | d5 | air |  |
| 6 | 68.05 | 0.8 | 1.84862 / 40 | element 4, asphere |
| 7 | 5.364 | 2.93 | air | asphere |
| 8 | -18.471 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 22.226 | 0.18 | air |  |
| 10 | 12.601 | 1.3 | 1.92286 / 18.9 | element 6 |
| 11 | -109.743 | d11 | air |  |
| 12 | infinity | 0.43 | air |  |
| 13 | 5.008 | 1.5 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -28.428 | 0.4 | air | asphere |
| 15 | 7.352 | 1.1 | 1.48749 / 70.2 | element 8 |
| 16 | 6.298 | 0.5 | 1.94595 / 18 | element 9 |
| 17 | 3.76 | 0.35 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 11.018 | 1.75 | 1.497 / 81.5 | element 10 |
| 20 | -39.365 | d20 | air |  |
| 21 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 3.64792E-08 | -7.41911E-10 |
| 7 | -2.03829 | 1.59317E-03 | -9.70842E-06 | 1.22842E-06 | 0 |
| 13 | -3.50406 | 2.75758E-03 | -9.1363E-05 | 7.38333E-06 | 0 |
| 14 | -38.6721 | 1.39448E-04 | 4.77069E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.04 | mm | 0.0282 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 6.02 | mm | 0.0241 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.79 | mm | 0.0312 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 6.67 | mm | 0.0267 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.92 | mm | 0.0317 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 22.36 | mm | 0.0894 | printed | lens table of Example 5 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.95 | mm | 0.0438 | printed | lens table of Example 5 in text.md |
| f_5 | focal length | position 5 | 49.41 | mm | 0.198 | printed | lens table of Example 5 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 6.25 | mm | 0.025 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
