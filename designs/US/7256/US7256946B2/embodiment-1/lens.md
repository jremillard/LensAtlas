# Zoom lens, 15 elements, 4.14 to 32.04 mm, f/2.9 to 3.93

- lens: US7256946B2/embodiment-1
- source: US7256946B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.14 to 32.04
- f_number: 2.9 to 3.93
- half_field_deg: 43.1 to 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens having a wide angle of view and
a high zooming ratio and a camera employing the same". It has 15 elements and 4 aspheric surfaces.
The focal length is 4.14 to 32.04 mm at f/2.9 to 3.93, with a half field of 43.1 to 6.6 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d24 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.14 | 2.9 | 43.1 | 1 | 15.825 | 1 | 1.5 | 1.99 | 1.086686 |
| 2 | 11.5 | 3.2 | 17.5 | 13.635 | 4.981 | 2.301 | 7.142 | 2.066 | 1.073178 |
| 3 | 32.04 | 3.93 | 6.6 | 32.628 | 1 | 3.448 | 13.24 | 1 | 1.043545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.081 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 36.445 | 3.96 | 1.48749 / 70.2 | element 2 |
| 3 | 175.805 | 0.1 | air |  |
| 4 | 40.466 | 3.5 | 1.497 / 81.5 | element 3 |
| 5 | 219.467 | d5 | air |  |
| 6 | 300 | 1.3 | 1.805 / 40.7 | element 4, asphere |
| 7 | 7.228 | 4.8 | air |  |
| 8 | -9.396 | 2.4 | 1.84666 / 23.8 | element 5 |
| 9 | -7.756 | 1 | 1.804 / 46.6 | element 6 |
| 10 | -12.198 | 0.1 | air |  |
| 11 | -27.523 | 1.96 | 1.84666 / 23.8 | element 7 |
| 12 | -13.008 | 0.41 | air |  |
| 13 | -10.143 | 0.9 | 1.83481 / 42.7 | element 8 |
| 14 | -35.66 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 9.069 | 4 | 1.5254 / 70.4 | element 9, asphere |
| 17 | -13.504 | 0.24 | air | asphere |
| 18 | -82.07 | 2.54 | 1.497 / 81.5 | element 10 |
| 19 | -9.464 | 1.05 | 1.84666 / 23.8 | element 11 |
| 20 | -12.363 | d20 | air |  |
| 21 | -22.552 | 3.17 | 1.48749 / 70.2 | element 12 |
| 22 | -9.481 | 1.12 | air |  |
| 23 | -16.805 | 1 | 1.83824 / 24.8 | element 13, asphere |
| 24 | 12.25 | d24 | air |  |
| 25 | 32.645 | 2.5 | 1.48749 / 70.2 | element 14 |
| 26 | -11.691 | 0.1 | air |  |
| 27 | -18.816 | 1.42 | 1.834 / 37.2 | element 15 |
| 28 | -16.21 | d28 | air |  |
| 29 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 1.5232E-04 | -9.9927E-07 | 3.7251E-09 | 2.397E-11 |
| 16 | -1 | -1.4993E-04 | -2.0729E-06 | -7.376E-08 | 0 |
| 17 | -1 | 1.5366E-04 | -3.0682E-06 | -5.4526E-08 | 0 |
| 23 | -1 | -7.8263E-04 | -2.1786E-05 | 4.2785E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.14 | mm | 0.0166 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 32.04 | mm | 0.128 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
