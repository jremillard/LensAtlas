# Zoom lens, 6 elements, 7.51 to 21.6 mm, f/3.51 to 6

- lens: US7646547B2/example-8
- source: US7646547B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.6
- f_number: 3.51 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 6 elements and 5 aspheric surfaces. The focal length is 7.51
to 21.6 mm at f/3.51 to 6. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.51 | 3.51 | not given | 16.39 | 3.07 | 3 |
| 2 | 13.06 | 4.47 | not given | 7.2 | 4.78 | 4.25 |
| 3 | 21.6 | 6 | not given | 2.45 | 5.36 | 8.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.195 | 0.7 | 1.90366 / 31.32 | element 1, asphere |
| 2 | 15.385 | 1.59 | 1.94595 / 17.98 | element 2 |
| 3 | 100 | d3 | air | asphere |
| 4 | infinity | -0.4 | air |  |
| 5 | 4.27 | 2.05 | 1.8061 / 40.73 | element 3, asphere |
| 6 | 8.64 | 0.7 | 1.84666 / 23.78 | element 4 |
| 7 | 3.448 | 2.05 | 1.58313 / 59.38 | element 5 |
| 8 | 10.474 | 0.64 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | -21.866 | 1.4 | 1.497 / 81.54 | element 6, asphere |
| 11 | -39.724 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.78784E-04 | 2.76422E-05 | -7.00116E-07 | 3.93777E-09 |
| 3 | 0 | -2.24857E-04 | 3.8295E-05 | -1.19949E-06 | 9.01148E-09 |
| 5 | -1.167 | 1.65148E-03 | 4.20736E-05 | 1.26868E-06 | 2.41296E-08 |
| 8 | 13.113 | 4.46574E-03 | 1.54812E-04 | 7.84953E-05 | 6.83402E-06 |
| 10 | 0 | 8.52136E-04 | 2.46109E-05 | -1.66769E-06 | 5.32946E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.56 | mm | 0.0182 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 13.06 | mm | 0.0522 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.81 | mm | 0.0232 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.9 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
