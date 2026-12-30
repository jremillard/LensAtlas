# Zoom lens, 11 elements, 5.13 to 58.77 mm, f/3.5 to 5.73

- lens: US8488251B2/example-2
- source: US8488251B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.13 to 58.77
- f_number: 3.5 to 5.73
- half_field_deg: 34.98 to 3.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the zoom lens". It has 11 elements and 2 aspheric surfaces. The focal length is 5.13 to
58.77 mm at f/3.5 to 5.73, with a half field of 34.98 to 3.9 degrees. The table gives 4 positions.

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
| 1 | 5.13 | 3.5 | 34.98 | 0.85 | 20.7 | 4.9 | 4.99 |
| 2 | 7.36 | 3.78 | 27.99 | 3.76 | 14.42 | 4.52 | 7.28 |
| 3 | 38.43 | 5.1 | 6.4 | 22.32 | 2.39 | 7.21 | 14.03 |
| 4 | 58.77 | 5.73 | 3.9 | 25.56 | 1.49 | 17.18 | 9.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.334 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 27.386 | 2.82 | 1.497 / 81.5 | element 2 |
| 3 | 184.015 | 0.2 | air |  |
| 4 | 28.593 | 2.25 | 1.6968 / 55.5 | element 3 |
| 5 | 129.921 | d5 | air |  |
| 6 | 596.413 | 0.8 | 1.83481 / 42.7 | element 4 |
| 7 | 6.794 | 3.15 | air |  |
| 8 | -19.052 | 0.65 | 1.6968 / 55.5 | element 5 |
| 9 | 27.361 | 0.92 | air |  |
| 10 | 16.564 | 1.26 | 1.94595 / 18 | element 6 |
| 11 | 78.364 | d11 | air |  |
| 12 | infinity | 1.1 | air |  |
| 13 | 6.249 | 2.6 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -20.019 | 1.32 | air | asphere |
| 15 | 22.644 | 0.7 | 1.8061 / 33.3 | element 8 |
| 16 | 5.457 | 0.41 | air |  |
| 17 | 8.162 | 2.2 | 1.48749 / 70.2 | element 9 |
| 18 | 35.34 | 0.6 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 18.057 | 2.35 | 1.65844 / 50.9 | element 10 |
| 21 | -23.293 | 0.8 | 1.84666 / 23.9 | element 11 |
| 22 | -241.242 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.0210117 | -3.88986E-04 | -6.43941E-06 | 4.92457E-07 | -2.84254E-08 |
| 14 | -9.71597 | 6.29353E-05 | 4.07868E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.52 | mm | 0.0261 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.0294 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.81 | mm | 0.0352 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 38.43 | mm | 0.154 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.56 | mm | 0.0622 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 58.77 | mm | 0.235 | printed | lens table of Example 2 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.65 | mm | 0.0426 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
