# Zoom lens, 9 elements, 1 to 3 mm, f/2.79 to 4.8

- lens: US6844986B2/embodiment-1
- source: US6844986B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.79 to 4.8
- half_field_deg: 30.95 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image taking apparatus using
the same". It has 9 elements and one aspheric surface. The focal length is 1 to 3 mm at f/2.79 to
4.8, with a half field of 30.95 to 11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.79 | 30.95 | 3.09 | 0.72 | 0.73 | 0.215217 |
| 2 | 1.97 | not given | not given | 1.23 | 2.16 | 0.54 | 0.219634 |
| 3 | 3 | 4.8 | 11.3 | 0.43 | 3.25 | 0.71 | 0.214411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.069 | 0.41 | 1.772499 / 49.6 | element 1 |
| 2 | -75.425 | 0.07 | air |  |
| 3 | 4.051 | 0.15 | 1.712995 / 53.9 | element 2 |
| 4 | 1.721 | 0.49 | air |  |
| 5 | -5.831 | 0.15 | 1.743997 / 44.8 | element 3 |
| 6 | 1.548 | 0.32 | air |  |
| 7 | 1.892 | 0.33 | 1.84666 / 23.9 | element 4 |
| 8 | 4.061 | d8 | air |  |
| 9 | infinity | 0.13 | air | stop |
| 10 | 0.832 | 0.4 | 1.7433 / 49.3 | element 5, asphere |
| 11 | 2.148 | 0.09 | 1.805181 / 25.4 | element 6 |
| 12 | 0.758 | 0.15 | air |  |
| 13 | 3.359 | 0.25 | 1.772499 / 49.6 | element 7 |
| 14 | -3.39 | d14 | air |  |
| 15 | 13.442 | 0.3 | 1.772499 / 49.6 | element 8 |
| 16 | -2.616 | 0.09 | 1.84666 / 23.9 | element 9 |
| 17 | -4.542 | d17 | air |  |
| 18 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.18387 | -1.23425E-01 | -1.4117E-01 | -1.16649E-01 | -5.80479E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.97 | mm | 0.00788 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
