# Zoom lens, 6 elements, 5.9 to 17.031 mm, f/2.83 to 5.06

- lens: US7738183B2/example-4
- source: US7738183B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 17.031
- f_number: 2.83 to 5.06
- half_field_deg: 31.04 to 11.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.9 to 17.031 mm at f/2.83
to 5.06, with a half field of 31.04 to 11.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.9 | 2.83275 | 31.0351 | 11.91515 | 4.59069 | 3.42005 | 0.501195 |
| 2 | 11.23263 | 3.90461 | 17.5388 | 4.16319 | 10.55465 | 2.40568 | 0.50185 |
| 3 | 17.03129 | 5.05956 | 11.7741 | 1.00536 | 15.84977 | 2.06015 | 0.50243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.154 | 1.3 | 1.882997 / 40.8 | element 1, asphere |
| 2 | 4.621 | 1.25 | air | asphere |
| 3 | 6.752 | 1.95 | 1.808095 / 22.8 | element 2 |
| 4 | 14.774 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.295 | 1.8 | 1.83 / 59 | element 3, asphere |
| 7 | 12.516 | 0.2 | air |  |
| 8 | 13.732 | 0.5 | 1.755199 / 27.5 | element 4 |
| 9 | 3.623 | 0.63 | air |  |
| 10 | 11.763 | 1.25 | 1.83 / 59 | element 5 |
| 11 | -23.823 | d11 | air |  |
| 12 | 18.956 | 1.3 | 1.83 / 59 | element 6 |
| 13 | 240.413 | d13 | air |  |
| 14 | infinity | 1.35 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0278352 | 4.84528E-05 | -1.47451E-06 | 2.46422E-08 | 0 |
| 2 | -1.31983 | 1.19356E-03 | 8.14552E-06 | -2.46989E-07 | 1.47594E-08 |
| 6 | -0.296087 | -6.06186E-05 | -1.20269E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.81036 | mm | 0.0192 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.23263 | mm | 0.0449 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.79598 | mm | 0.0152 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.03129 | mm | 0.0681 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.45045 | mm | 0.0138 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
