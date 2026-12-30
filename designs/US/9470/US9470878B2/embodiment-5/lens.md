# Zoom lens, 12 elements, 4.5 to 100 mm, f/3.4 to 7.1

- lens: US9470878B2/embodiment-5
- source: US9470878B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 100
- f_number: 3.4 to 7.1
- half_field_deg: 34.36 to 2.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.5 to 100 mm at f/3.4 to
7.1, with a half field of 34.36 to 2.18 degrees. The table gives 3 positions.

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
| 1 | 4.5 | 3.4 | 34.36 | 0.73 | 14.72 | 6.95 | 2.13 |
| 2 | 19.7 | 4.62 | 11.13 | 15.85 | 3.86 | 5.96 | 10.6 |
| 3 | 100 | 7.1 | 2.18 | 27.33 | 0.47 | 26.1 | 2.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.206 | 0.82 | 1.85478 / 24.8 | element 1 |
| 2 | 29.47 | 3.6 | 1.497 / 81.5 | element 2 |
| 3 | -645.372 | 0.05 | air |  |
| 4 | 27.731 | 2.9 | 1.713 / 53.9 | element 3 |
| 5 | 128.042 | d5 | air |  |
| 6 | -391.885 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.672 | 2.08 | air | asphere |
| 8 | -13 | 0.3 | 1.7725 / 49.6 | element 5 |
| 9 | 13 | 0.17 | air |  |
| 10 | 10.234 | 1.4 | 1.95906 / 17.5 | element 6 |
| 11 | 63.213 | d11 | air |  |
| 12 | infinity | -0.2 | air | stop |
| 13 | 5.75 | 1.6 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -44.565 | 0.05 | air | asphere |
| 15 | 6.656 | 1.4 | 1.60311 / 60.6 | element 8 |
| 16 | 158.946 | 0.3 | 2.001 / 29.1 | element 9 |
| 17 | 4.3 | 0.5 | air |  |
| 18 | 11.565 | 1 | 1.91082 / 35.3 | element 10 |
| 19 | 40.961 | d19 | air |  |
| 20 | 13.827 | 2.8 | 1.7725 / 49.6 | element 11 |
| 21 | -32.346 | 0.4 | 1.92286 / 18.9 | element 12 |
| 22 | -211.75 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 3147.33 | -3.99973E-05 | -1.03888E-07 | 1.75141E-07 | -4.16277E-09 |
| 7 | 0.72119 | -1.5758E-04 | 6.67071E-06 | -4.34025E-07 | 3.41279E-08 |
| 13 | -0.35696 | -2.76368E-04 | 5.94185E-06 | -5.23976E-07 | -3.97152E-08 |
| 14 | 43.828 | 4.41443E-05 | 1.38683E-05 | -1.28696E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.56 | mm | 0.0142 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 19.7 | mm | 0.0788 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.03 | mm | 0.0481 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.28 | mm | 0.05 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
