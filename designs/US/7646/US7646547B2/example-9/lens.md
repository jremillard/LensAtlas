# Zoom lens, 6 elements, 7.51 to 21.62 mm, f/3.52 to 6

- lens: US7646547B2/example-9
- source: US7646547B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.62
- f_number: 3.52 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 6 elements and 6 aspheric surfaces. The focal length is 7.51
to 21.62 mm at f/3.52 to 6. The table gives 3 positions.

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
| 1 | 7.51 | 3.52 | not given | 16.73 | 3.07 | 3 |
| 2 | 13.5 | 4.55 | not given | 7.06 | 4.92 | 4.32 |
| 3 | 21.62 | 6 | not given | 2.66 | 5.36 | 8.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.308 | 0.7 | 1.90366 / 31.32 | element 1, asphere |
| 2 | 16.048 | 1 | 1.94595 / 17.98 | element 2, asphere |
| 3 | 100 | d3 | air | asphere |
| 4 | infinity | -0.4 | air |  |
| 5 | 4.271 | 2.05 | 1.8061 / 40.73 | element 3, asphere |
| 6 | 8.578 | 0.7 | 1.84666 / 23.78 | element 4 |
| 7 | 3.448 | 2.02 | 1.58313 / 59.38 | element 5 |
| 8 | 10.473 | 0.64 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | -20.803 | 1.4 | 1.497 / 81.54 | element 6, asphere |
| 11 | -36.578 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.62082E-04 | 2.91039E-05 | -6.77478E-07 | 2.77738E-09 |
| 2 | -7.78 | 1.4865E-04 | 3.03155E-05 | -5.73951E-08 | -2.86094E-08 |
| 3 | 0 | -2.17097E-04 | 4.05765E-05 | -1.09478E-06 | 5.48292E-09 |
| 5 | -1.161 | 1.65505E-03 | 4.06561E-05 | 1.08671E-06 | 6.57786E-08 |
| 8 | 13.238 | 4.49522E-03 | 1.09698E-04 | 8.56693E-05 | 6.16944E-06 |
| 10 | 0 | 8.44619E-04 | 1.12866E-05 | 3.76746E-07 | 3.8877E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.58 | mm | 0.0183 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.9 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 21.62 | mm | 0.0865 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.9 | mm | 0.051 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
