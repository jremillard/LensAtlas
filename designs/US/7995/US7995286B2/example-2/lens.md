# Zoom lens, 11 elements, 5.13 to 58.52 mm, f/3.6 to 5.78

- lens: US7995286B2/example-2
- source: US7995286B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.13 to 58.52
- f_number: 3.6 to 5.78
- half_field_deg: 35.68 to 17.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 5.13 to 58.52
mm at f/3.6 to 5.78, with a half field of 35.68 to 17.84 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.6 | 35.68 | 0.8 | 15.63 | 5.42 | 5.36 |
| 2 | 8.46 | 4.24 | 17.84 | 3.01 | 8.56 | 6.85 | 8.12 |
| 3 | 21.73 | 5.1 | 8.92 | 14.28 | 3.33 | 10.4 | 11.2 |
| 4 | 58.52 | 5.78 | 17.84 | 23.12 | 0.6 | 19.06 | 4.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.335 | 1.15 | 1.84666 / 23.9 | element 1 |
| 2 | 27.09 | 3.2 | 1.48749 / 70.2 | element 2 |
| 3 | -217.337 | 0.2 | air |  |
| 4 | 23.552 | 2.3 | 1.6968 / 55.5 | element 3 |
| 5 | 70.228 | d5 | air |  |
| 6 | 65.879 | 1 | 1.84862 / 40 | element 4, asphere |
| 7 | 4.81 | 3.13 | air | asphere |
| 8 | -11.695 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | -79.58 | 0.2 | air |  |
| 10 | 17.486 | 1.35 | 1.94595 / 18 | element 6 |
| 11 | -157.677 | d11 | air |  |
| 12 | infinity | -0.2 | air |  |
| 13 | 10.042 | 1.65 | 1.76753 / 49.3 | element 7, asphere |
| 14 | -37.51 | 2.5 | air |  |
| 15 | 31.005 | 0.6 | 1.92286 / 18.9 | element 8 |
| 16 | 9.117 | 0.52 | air |  |
| 17 | -34.472 | 1.2 | 1.48749 / 70.2 | element 9 |
| 18 | -8.198 | -0.1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 12.715 | 2.65 | 1.48749 / 70.2 | element 10 |
| 21 | -17.995 | 0.6 | 1.834 / 37.2 | element 11 |
| 22 | -46.607 | d22 | air |  |
| 23 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | -5.39028E-08 | 8.28382E-10 |
| 7 | -1.93021 | 1.79188E-03 | 8.34873E-07 | 7.24157E-08 | 0 |
| 13 | -3.77479 | 1.58413E-04 | 4.53171E-07 | -2.49737E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.91 | mm | 0.0276 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.46 | mm | 0.0338 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.67 | mm | 0.0387 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 21.73 | mm | 0.0869 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.75 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 58.52 | mm | 0.234 | printed | lens table of Example 2 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.32 | mm | 0.0293 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
