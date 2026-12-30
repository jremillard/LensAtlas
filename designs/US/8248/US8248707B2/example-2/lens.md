# Zoom lens, 11 elements, 4.79 to 94.51 mm, f/1.65 to 3.5

- lens: US8248707B2/example-2
- source: US8248707B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 94.51
- f_number: 1.65 to 3.5
- half_field_deg: 33.7 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.79 to 94.51 mm at
f/1.65 to 3.5, with a half field of 33.7 to 1.8 degrees. The table gives 3 positions.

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
| 1 | 4.79 | 1.65 | 33.7 | 0.75 | 27.16 | 9.79 | 6.84 |
| 2 | 28.8 | 3.06 | 6 | 20.29 | 7.62 | 4.44 | 12.2 |
| 3 | 94.51 | 3.5 | 1.8 | 26.46 | 1.45 | 14.5 | 2.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.056 | 1.6 | 1.84666 / 23.9 | element 1 |
| 2 | 27.426 | 6.97 | 1.6968 / 55.5 | element 2 |
| 3 | 14215.813 | 0.17 | air |  |
| 4 | 26.685 | 3.36 | 1.804 / 46.6 | element 3 |
| 5 | 65.55 | d5 | air |  |
| 6 | 67.371 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 6.752 | 1.89 | air |  |
| 8 | 17.676 | 0.5 | 1.7725 / 49.6 | element 5 |
| 9 | 10.227 | 1.99 | air |  |
| 10 | -23.921 | 0.5 | 1.804 / 46.6 | element 6 |
| 11 | 47.138 | 0.31 | air |  |
| 12 | 15.385 | 1.74 | 1.94595 / 18 | element 7 |
| 13 | 155.525 | d13 | air |  |
| 14 | infinity | 1.3 | air | stop |
| 15 | 10.789 | 4.29 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -30.027 | 0.5 | air | asphere |
| 17 | 16.148 | 0.8 | 1.84666 / 23.9 | element 9 |
| 18 | 9.383 | d18 | air |  |
| 19 | 18.143 | 3.31 | 1.51633 / 64.1 | element 10 |
| 20 | -8.905 | 0.6 | 1.84666 / 23.9 | element 11 |
| 21 | -14.452 | d21 | air |  |
| 22 | infinity | 2.25 | 1.51633 / 64.1 |  |
| 23 | infinity | 3.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 |
|---|---|---|---|---|---|
| 15 | -0.906891 | -1.0353E-05 | 3.25109E-06 | -2.6061E-08 | -9.36882E-10 |
| 16 | -19.3183 | -7.69346E-06 | 6.25992E-06 | -1.26916E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.0192 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.71 | mm | 0.0468 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 28.8 | mm | 0.115 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.06 | mm | 0.0682 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 94.51 | mm | 0.378 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
