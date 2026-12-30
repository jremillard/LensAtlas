# Zoom lens, 12 elements, 4.38 to 189.5 mm, f/3.51 to 6.8

- lens: US9599800B2/embodiment-2
- source: US9599800B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 189.5
- f_number: 3.51 to 6.8
- half_field_deg: 35.95 to 1.17
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 4.38 to 189.5
mm at f/3.51 to 6.8, with a half field of 35.95 to 1.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.38 | 3.51 | 35.95 | 0.8 | 30.4 | 7.86 | 2.85 | 3 | 6.39 |
| 2 | 12.22 | 4.52 | 17.59 | 15.56 | 9.59 | 6.47 | 4.31 | 3.92 | 13.23 |
| 3 | 189.5 | 6.8 | 1.17 | 59.68 | 1.41 | 0.49 | 11.18 | 18.91 | 4.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.91 | 1.2 | 1.834 / 37.2 | element 1 |
| 2 | 44.379 | 4.52 | 1.497 / 81.5 | element 2 |
| 3 | -154.372 | 0.05 | air |  |
| 4 | 36.679 | 3.05 | 1.48749 / 70.2 | element 3 |
| 5 | 114.342 | d5 | air |  |
| 6 | 511.353 | 0.6 | 1.83481 / 42.7 | element 4 |
| 7 | 7.746 | 4.4 | air |  |
| 8 | -20.292 | 0.5 | 1.804 / 46.6 | element 5 |
| 9 | 45.085 | 0.05 | air |  |
| 10 | 19.048 | 1.93 | 1.94595 / 18 | element 6 |
| 11 | 1484.667 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 8.626 | 2.75 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -37.442 | 2.59 | air | asphere |
| 15 | 26.631 | 0.4 | 1.8061 / 33.3 | element 8 |
| 16 | 8.839 | 0.91 | air |  |
| 17 | 16.419 | 1.88 | 1.4971 / 81.6 | element 9, asphere |
| 18 | -20.554 | 1.6 | air | asphere |
| 19 | infinity | d19 | air | stop |
| 20 | -31.14 | 0.7 | 1.5316 / 55.8 | element 10, asphere |
| 21 | 26.925 | d21 | air | asphere |
| 22 | 16.993 | 2.9 | 1.5316 / 55.8 | element 11 |
| 23 | -20.141 | 0.3 | air |  |
| 24 | -24.266 | 0.7 | 1.6354 / 23.9 | element 12 |
| 25 | -59.034 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.278153 | -8.15659E-05 | -3.38954E-06 | -3.59757E-08 |
| 14 | 0 | 1.05237E-04 | -5.31712E-06 | 0 |
| 17 | 0 | -2.91488E-05 | -1.81455E-06 | 0 |
| 18 | 0 | -3.1136E-05 | 2.09343E-07 | 0 |
| 20 | -0.274527 | 2.28656E-05 | 0 | 0 |
| 21 | 1.00918 | 5.25368E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.58 | mm | 0.0303 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.22 | mm | 0.0489 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.42 | mm | 0.0577 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 189.5 | mm | 0.758 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.74 | mm | 0.0948 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
