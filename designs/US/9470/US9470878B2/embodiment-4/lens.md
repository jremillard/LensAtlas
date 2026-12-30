# Zoom lens, 12 elements, 4.63 to 110 mm, f/3.11 to 7.1

- lens: US9470878B2/embodiment-4
- source: US9470878B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 110
- f_number: 3.11 to 7.1
- half_field_deg: 33.6 to 1.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.63 to 110 mm at f/3.11
to 7.1, with a half field of 33.6 to 1.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.025 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.11 | 33.6 | 0.94 | 14.75 | 7.22 | 2.78 |
| 2 | 21.13 | 4.21 | 10.39 | 16.2 | 3.73 | 7.46 | 11.83 |
| 3 | 110 | 7.1 | 1.98 | 26.62 | 0.48 | 34.65 | 4.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.692 | 0.82 | 1.85478 / 24.8 | element 1 |
| 2 | 29.862 | 3.6 | 1.497 / 81.5 | element 2 |
| 3 | -318.141 | 0.05 | air |  |
| 4 | 26.991 | 2.9 | 1.713 / 53.9 | element 3 |
| 5 | 105.366 | d5 | air |  |
| 6 | -590.002 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.604 | 2.4 | air | asphere |
| 8 | -13 | 0.3 | 1.7725 / 49.6 | element 5 |
| 9 | 13 | 0.17 | air |  |
| 10 | 10.74 | 1.4 | 1.95906 / 17.5 | element 6 |
| 11 | 79.954 | d11 | air |  |
| 12 | infinity | -0.2 | air | stop |
| 13 | 6.255 | 1.6 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -43.194 | 0.05 | air | asphere |
| 15 | 5.805 | 1.4 | 1.60311 / 60.6 | element 8 |
| 16 | 28.065 | 0.3 | 2.001 / 29.1 | element 9 |
| 17 | 4.3 | 0.5 | air |  |
| 18 | 24.758 | 1 | 1.883 / 40.8 | element 10 |
| 19 | 1095.879 | d19 | air |  |
| 20 | 14.97 | 2.8 | 1.7725 / 49.6 | element 11 |
| 21 | -23.727 | 0.4 | 1.92286 / 18.9 | element 12 |
| 22 | -73.845 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.00557886 | -8.88296E-05 | -1.90185E-06 | 2.67477E-07 | -5.0502E-09 |
| 7 | 0.0884203 | -7.78893E-05 | 2.12481E-05 | -1.56802E-06 | 8.39696E-08 |
| 13 | -0.32069 | -2.28541E-04 | 1.05204E-05 | -6.69298E-07 | 5.79791E-08 |
| 14 | -14.3667 | 7.08432E-05 | 6.75386E-06 | 3.44794E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.22 | mm | 0.0169 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 21.13 | mm | 0.0845 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.27 | mm | 0.0531 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 110 | mm | 0.44 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.35 | mm | 0.055 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
