# Zoom lens, 11 elements, 4.26 to 62.98 mm, f/1.85 to 3.09

- lens: US8390936B2/example-1
- source: US8390936B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.26 to 62.98
- f_number: 1.85 to 3.09
- half_field_deg: 27.87 to 2.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 11 elements and 2 aspheric surfaces. The focal length is 4.26 to 62.98 mm at
f/1.85 to 3.09, with a half field of 27.87 to 2.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.26 | 1.85 | 27.87 | 0.65 | 19.8 | 5.88 | 6.79 |
| 2 | 22.5 | 2.76 | 5.71 | 15.08 | 5.38 | 2.2 | 10.46 |
| 3 | 62.98 | 3.09 | 2.05 | 19.63 | 0.82 | 8.29 | 4.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.524 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 20.941 | 4.7 | 1.60311 / 60.6 | element 2 |
| 3 | 991.493 | 0.2 | air |  |
| 4 | 20.344 | 3.09 | 1.6968 / 55.5 | element 3 |
| 5 | 56.718 | d5 | air |  |
| 6 | 43.614 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 5.143 | 2.38 | air |  |
| 8 | -22.11 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 12.639 | 0.52 | air |  |
| 10 | 10.317 | 1.48 | 1.92286 / 18.9 | element 6 |
| 11 | 54.045 | d11 | air |  |
| 12 | 9.76 | 2.37 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -114.532 | 1.4 | air |  |
| 14 | infinity | 2.3 | air | stop |
| 15 | 50.939 | 0.6 | 1.84666 / 26.8 | element 8 |
| 16 | 9.313 | 0.13 | air |  |
| 17 | 10.093 | 1.94 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -64.391 | d18 | air |  |
| 19 | 15.566 | 1.88 | 1.804 / 46.6 | element 10 |
| 20 | -16.628 | 0.55 | 1.92286 / 18.9 | element 11 |
| 21 | -46.465 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.906819 | 3.08508E-05 | -9.43703E-08 | 5.8116E-09 |
| 17 | -0.296495 | -1.68284E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.26 | mm | 0.017 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.44 | mm | 0.0338 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 22.5 | mm | 0.09 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.12 | mm | 0.0485 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 62.98 | mm | 0.252 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.03 | mm | 0.0315 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
