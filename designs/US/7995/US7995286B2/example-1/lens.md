# Zoom lens, 10 elements, 5.13 to 49.41 mm, f/3.6 to 5.44

- lens: US7995286B2/example-1
- source: US7995286B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.13 to 49.41
- f_number: 3.6 to 5.44
- half_field_deg: 35.68 to 17.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 5.13 to 49.41
mm at f/3.6 to 5.44, with a half field of 35.68 to 17.84 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.6 | 35.68 | 0.8 | 14.55 | 5.15 | 5.1 |
| 2 | 8.6 | 4.29 | 17.84 | 2.59 | 7.37 | 6.25 | 8.06 |
| 3 | 13.6 | 4.76 | 17.84 | 7.93 | 4.47 | 7.38 | 10.02 |
| 4 | 49.41 | 5.44 | 17.84 | 21.91 | 0.6 | 15.13 | 5.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.991 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 23.467 | 3.05 | 1.48749 / 70.2 | element 2 |
| 3 | 410.568 | 0.2 | air |  |
| 4 | 24.414 | 2.35 | 1.6968 / 55.5 | element 3 |
| 5 | 92.061 | d5 | air |  |
| 6 | 105.108 | 1 | 1.84862 / 40 | element 4, asphere |
| 7 | 4.72 | 2.8 | air | asphere |
| 8 | -17.005 | 0.6 | 1.713 / 53.9 | element 5 |
| 9 | 114.238 | 0.2 | air |  |
| 10 | 12.565 | 1.3 | 1.94595 / 18 | element 6 |
| 11 | 54.984 | d11 | air |  |
| 12 | infinity | -0.2 | air |  |
| 13 | 9.406 | 1.65 | 1.76753 / 49.3 | element 7, asphere |
| 14 | -28.447 | 2.5 | air |  |
| 15 | 42.142 | 0.6 | 1.92286 / 18.9 | element 8 |
| 16 | 8.493 | 0.49 | air |  |
| 17 | -59.394 | 1.25 | 1.48749 / 70.2 | element 9 |
| 18 | -7.856 | -0.1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 12.4 | 1.75 | 1.48749 / 70.2 | element 10 |
| 21 | 601.583 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | -6.14276E-08 | 9.77866E-10 |
| 7 | -1.56696 | 1.44884E-03 | 1.52014E-05 | -4.75276E-07 | 0 |
| 13 | -4.57127 | 3.14925E-04 | -5.97405E-06 | -9.88344E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.63 | mm | 0.0265 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.59 | mm | 0.0384 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 13.6 | mm | 0.0544 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.54 | mm | 0.0462 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 49.41 | mm | 0.198 | printed | lens table of Example 1 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.95 | mm | 0.0278 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
