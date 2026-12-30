# Zoom lens, 13 elements, 9.47 to 90.38 mm, f/2.88 to 5.77

- lens: US9880376B2/embodiment-5
- source: US9880376B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.47 to 90.38
- f_number: 2.88 to 5.77
- half_field_deg: 40.5 to 4.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 9.47 to 90.38
mm at f/2.88 to 5.77, with a half field of 40.5 to 4.94 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 9.47 | 2.88 | 40.5 | 0.87 | 19.84 | 4.54 | 3.71 |
| 2 | 36.55 | 4.86 | 12.2 | 19.89 | 5.6 | 10.71 | 13.97 |
| 3 | 90.38 | 5.77 | 4.94 | 33.37 | 0.34 | 11.13 | 20.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.391 | 1.38 | 1.90366 / 31.3 | element 1 |
| 2 | 34.868 | 4.72 | 1.497 / 81.5 | element 2 |
| 3 | 338.436 | 0.17 | air |  |
| 4 | 38.971 | 3.96 | 1.59522 / 67.7 | element 3 |
| 5 | 346.082 | d5 | air |  |
| 6 | 5606.902 | 0.79 | 1.83481 / 42.7 | element 4 |
| 7 | 9.859 | 4.71 | air |  |
| 8 | -25.716 | 0.6 | 1.59522 / 67.7 | element 5 |
| 9 | 27.539 | 0.17 | air |  |
| 10 | 18.412 | 1.8 | 1.95906 / 17.5 | element 6 |
| 11 | 52.663 | d11 | air |  |
| 12 | 12.985 | 1.96 | 1.76802 / 49.2 | element 7, asphere |
| 13 | -555.243 | 0.43 | air | asphere |
| 14 | 8.824 | 2.16 | 1.497 / 81.5 | element 8 |
| 15 | 39.535 | 0.75 | 1.69895 / 30.1 | element 9 |
| 16 | 7 | 3.37 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 5.5 | air |  |
| 19 | 19.968 | 2.56 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -13.966 | 0.6 | 2.001 / 29.1 | element 11 |
| 21 | -24.109 | d21 | air |  |
| 22 | -25.072 | 0.6 | 1.497 / 81.5 | element 12 |
| 23 | 152.545 | d23 | air |  |
| 24 | 16.123 | 3.54 | 1.497 / 81.5 | element 13 |
| 25 | 120.207 | 2.64 | air |  |
| 26 | infinity | 2.93 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 12 | -0.845227 | 1.3944E-05 |
| 13 | -8685.05 | 4.10606E-06 |
| 19 | -3.85528 | 4.55958E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.47 | mm | 0.0379 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.57 | mm | 0.0223 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 36.55 | mm | 0.146 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.57 | mm | 0.0223 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 90.38 | mm | 0.362 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.57 | mm | 0.0452 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
