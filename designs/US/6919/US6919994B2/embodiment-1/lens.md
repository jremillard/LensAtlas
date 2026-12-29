# Zoom lens, 7 elements, 8 to 22.01 mm, f/2.89 to 5.06

- lens: US6919994B2/embodiment-1
- source: US6919994B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8 to 22.01
- f_number: 2.89 to 5.06
- half_field_deg: 31.95 to 12.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens including at least four aspheric
surfaces". It has 7 elements and 6 aspheric surfaces. The focal length is 8 to 22.01 mm at f/2.89 to
5.06, with a half field of 31.95 to 12.35 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 8 | 2.89 | 31.95 | 17.03 | 8.56 | 1.017656 |
| 2 | 22.01 | 5.06 | 12.35 | 2.6 | 23 | 1.034988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.214 | 1.2 | 1.8061 / 40.7 | element 1, asphere |
| 2 | 6.467 | 3.59 | air | asphere |
| 3 | 12.634 | 1.91 | 1.92285 / 20.9 | element 2 |
| 4 | 24.05 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 6.617 | 2.28 | 1.6935 / 53.2 | element 3, asphere |
| 7 | 41.418 | 0.65 | air | asphere |
| 8 | 36.304 | 1.78 | 1.713 / 53.9 | element 4 |
| 9 | -14 | 0.55 | 1.84665 / 23.9 | element 5 |
| 10 | 49.614 | 0.53 | air |  |
| 11 | 857.306 | 1 | 1.72249 / 29.2 | element 6, asphere |
| 12 | 25.755 | d12 | air | asphere |
| 13 | 91.393 | 1.92 | 1.48749 / 70.4 | element 7 |
| 14 | -26.397 | 3.53 | air |  |
| 15 | infinity | 1.08 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.00679 | 1.17107E-04 | -4.75153E-06 | 8.18901E-08 | -5.81788E-10 |
| 2 | -2.9716 | 1.22469E-03 | -2.34701E-05 | 3.87317E-07 | -3.25219E-09 |
| 6 | 0.28504 | -6.39013E-05 | -1.47297E-06 | -5.95988E-08 | -6.68611E-09 |
| 7 | 0.06223 | 2.62958E-04 | -3.42243E-06 | -3.38805E-07 | -2.88129E-10 |
| 11 | -7.84343 | 1.68951E-03 | -8.33833E-05 | -2.64899E-06 | -1.0694E-08 |
| 12 | 3.45181 | 2.76552E-03 | -3.84376E-05 | -1.51248E-06 | -4.20761E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 22.01 | mm | 0.088 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
