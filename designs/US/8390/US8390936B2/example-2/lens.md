# Zoom lens, 10 elements, 3.62 to 72.39 mm, f/1.85 to 3.5

- lens: US8390936B2/example-2
- source: US8390936B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.62 to 72.39
- f_number: 1.85 to 3.5
- half_field_deg: 28.9 to 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 10 elements and 2 aspheric surfaces. The focal length is 3.62 to 72.39 mm at
f/1.85 to 3.5, with a half field of 28.9 to 1.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.62 | 1.85 | 28.9 | 0.55 | 22.28 | 5.63 | 6.67 |
| 2 | 9.89 | 2.2 | 11.44 | 10.66 | 12.16 | 3.06 | 9.24 |
| 3 | 72.39 | 3.5 | 1.58 | 20.78 | 2.05 | 9.44 | 2.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.894 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 23 | 4.66 | 1.60311 / 60.6 | element 2 |
| 3 | -280.034 | 0.2 | air |  |
| 4 | 20.274 | 2.7 | 1.6968 / 55.5 | element 3 |
| 5 | 51.12 | d5 | air |  |
| 6 | 28.122 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 6.54 | 2.26 | air |  |
| 8 | -18.942 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 7.022 | 0.86 | air |  |
| 10 | 8.972 | 1.52 | 1.92286 / 18.9 | element 6 |
| 11 | 36.078 | d11 | air |  |
| 12 | infinity | 1.56 | air | stop |
| 13 | 6.952 | 3.01 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -42.383 | 0.15 | air | asphere |
| 15 | 10.978 | 0.7 | 1.8466 / 23.4 | element 8 |
| 16 | 6.327 | d16 | air |  |
| 17 | 12.88 | 2.95 | 1.48749 / 70.2 | element 9 |
| 18 | -5.663 | 0.6 | 1.8061 / 33.3 | element 10 |
| 19 | -9.592 | d19 | air |  |
| 20 | infinity | 2 | 1.51633 / 64.1 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.549204 | -5.53825E-06 | -2.35506E-07 | 9.95678E-09 |
| 14 | -37.7037 | 2.03627E-04 | -2.32415E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.62 | mm | 0.0145 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.99 | mm | 0.036 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.89 | mm | 0.0396 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.56 | mm | 0.0462 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 72.39 | mm | 0.29 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.18 | mm | 0.0362 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
