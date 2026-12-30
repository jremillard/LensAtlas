# Zoom lens, 10 elements, 4.3 to 42.4 mm, f/3.6 to 5.15

- lens: US7995286B2/example-3
- source: US7995286B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.3 to 42.4
- f_number: 3.6 to 5.15
- half_field_deg: 39.02 to 19.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 4.3 to 42.4 mm
at f/3.6 to 5.15, with a half field of 39.02 to 19.51 degrees. The table gives 5 positions.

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
| 1 | 4.3 | 3.6 | 39.02 | 0.8 | 14.16 | 5.21 | 4.6 |
| 2 | 6.15 | 4.07 | 19.51 | 1 | 8.71 | 6.46 | 6.14 |
| 3 | 8.4 | 4.5 | 19.51 | 3.45 | 6.42 | 8.45 | 6.84 |
| 4 | 20.13 | 4.81 | 9.755 | 14.45 | 2.66 | 8.82 | 8.87 |
| 5 | 42.4 | 5.15 | 19.51 | 20.42 | 0.68 | 12.9 | 5.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.793 | 0.85 | 1.92286 / 18.9 | element 1 |
| 2 | 25.237 | 2.8 | 1.6968 / 55.5 | element 2 |
| 3 | 189.882 | 0.2 | air |  |
| 4 | 24.986 | 1.9 | 1.7725 / 49.6 | element 3 |
| 5 | 58.352 | d5 | air |  |
| 6 | -61426.222 | 0.85 | 1.84862 / 40 | element 4, asphere |
| 7 | 4.62 | 2.91 | air | asphere |
| 8 | -19.907 | 0.55 | 1.713 / 53.9 | element 5 |
| 9 | 25.51 | 0.2 | air |  |
| 10 | 12.054 | 1.15 | 1.94595 / 18 | element 6 |
| 11 | 108.693 | d11 | air |  |
| 12 | infinity | -0.2 | air |  |
| 13 | 8.253 | 1.2 | 1.76753 / 49.3 | element 7, asphere |
| 14 | -34.623 | 2.1 | air |  |
| 15 | 24.644 | 0.5 | 1.94595 / 18 | element 8 |
| 16 | 7.483 | 0.58 | air |  |
| 17 | -87.667 | 0.95 | 1.497 / 81.5 | element 9 |
| 18 | -8.052 | -0.1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 11.25 | 1.75 | 1.48749 / 70.2 | element 10 |
| 21 | -168.108 | d21 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | 9.71865E-09 | -1.78827E-10 |
| 7 | -2.0037 | 2.0666E-03 | -1.13015E-05 | 8.35449E-07 | 0 |
| 13 | -6.73213 | 1.05442E-03 | -5.4041E-05 | 2.742E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.63 | mm | 0.0225 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.15 | mm | 0.0246 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.17 | mm | 0.0287 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 8.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.86 | mm | 0.0314 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 20.13 | mm | 0.0805 | printed | lens table of Example 3 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_5 | focal length | position 5 | 42.4 | mm | 0.17 | printed | lens table of Example 3 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 6.58 | mm | 0.0263 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
