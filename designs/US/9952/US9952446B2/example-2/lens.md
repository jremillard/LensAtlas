# Zoom lens, 12 elements, 17.89 to 85.85 mm, f/1.85 to 2.47

- lens: US9952446B2/example-2
- source: US9952446B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.89 to 85.85
- f_number: 1.85 to 2.47
- half_field_deg: 9.52 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 17.89 to 85.85
mm at f/1.85 to 2.47, with a half field of 9.52 to 2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 4.985 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 17.89 | 1.85 | 9.52 | 2.11 | 20.49 | 4.13 | 4.62 |
| 2 | 46.22 | 2.1 | 3.71 | 14.67 | 7.94 | 5.18 | 3.57 |
| 3 | 85.85 | 2.47 | 2 | 21.14 | 1.47 | 1.68 | 7.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.569 | 5.2 | 1.48749 / 70.2 | element 1 |
| 2 | -1625.085 | 0.15 | air |  |
| 3 | 30.944 | 4.8 | 1.497 / 81.5 | element 2 |
| 4 | 93.502 | 9.97 | air |  |
| 5 | 18.656 | 5 | 1.48749 / 70.2 | element 3 |
| 6 | 289.077 | 1 | 1.8061 / 33.3 | element 4 |
| 7 | 16.267 | d7 | air |  |
| 8 | 23.763 | 0.6 | 1.83481 / 42.7 | element 5 |
| 9 | 8.833 | 1.79 | air |  |
| 10 | -12.208 | 0.5 | 1.6968 / 55.5 | element 6 |
| 11 | 28.817 | 1.58 | air |  |
| 12 | 28.802 | 1.3 | 1.85478 / 24.8 | element 7 |
| 13 | -54.459 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 12.471 | 3.6 | 1.6935 / 53.2 | element 8, asphere |
| 16 | -27.368 | 2.45 | air | asphere |
| 17 | 74.065 | 0.6 | 1.85478 / 24.8 | element 9 |
| 18 | 9.026 | 3.6 | 1.48749 / 70.2 | element 10 |
| 19 | -18.383 | d19 | air |  |
| 20 | -64.502 | 0.55 | 1.63854 / 55.4 | element 11 |
| 21 | 10.376 | d21 | air |  |
| 22 | 21.255 | 1.8 | 2.001 / 29.1 | element 12 |
| 23 | -35.167 | 2 | air |  |
| 24 | infinity | 2.34 | 1.51633 / 64.1 |  |
| 25 | infinity | 3.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.62351 | -3.47317E-05 | 2.53574E-07 | 1.50103E-09 |
| 16 | 0 | 9.05548E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.89 | mm | 0.0716 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.85 | mm | 0.0274 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 46.22 | mm | 0.185 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.85 | mm | 0.0274 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 85.85 | mm | 0.343 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.85 | mm | 0.0429 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
