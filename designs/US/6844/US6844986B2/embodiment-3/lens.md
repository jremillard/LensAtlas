# Zoom lens, 9 elements, 1 to 3 mm, f/2.8 to 5.2

- lens: US6844986B2/embodiment-3
- source: US6844986B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.8 to 5.2
- half_field_deg: 30.95 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image taking apparatus using
the same". It has 9 elements and one aspheric surface. The focal length is 1 to 3 mm at f/2.8 to
5.2, with a half field of 30.95 to 11.3 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.8 | 30.95 | 2.86 | 0.87 | 0.81 | 0.217106 |
| 2 | 1.71 | not given | not given | 1.43 | 1.98 | 0.71 | 0.207002 |
| 3 | 3 | 5.2 | 11.3 | 0.41 | 3.48 | 1 | 0.189799 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.629 | 0.44 | 1.772499 / 49.6 | element 1 |
| 2 | -69.26 | 0.04 | air |  |
| 3 | 3.085 | 0.15 | 1.712995 / 53.9 | element 2 |
| 4 | 1.526 | 0.62 | air |  |
| 5 | -3.76 | 0.15 | 1.785896 / 44.2 | element 3 |
| 6 | 1.563 | 0.27 | air |  |
| 7 | 1.855 | 0.29 | 1.84666 / 23.9 | element 4 |
| 8 | 4.519 | d8 | air |  |
| 9 | infinity | 0.13 | air | stop |
| 10 | 0.835 | 0.4 | 1.583126 / 59.4 | element 5, asphere |
| 11 | 2.191 | 0.09 | 1.761821 / 26.5 | element 6 |
| 12 | 0.909 | 0.13 | air |  |
| 13 | 6.364 | 0.25 | 1.712995 / 53.9 | element 7 |
| 14 | -2.07 | d14 | air |  |
| 15 | 19.25 | 0.3 | 1.772499 / 49.6 | element 8 |
| 16 | -2.573 | 0.09 | 1.84666 / 23.9 | element 9 |
| 17 | -4.634 | d17 | air |  |
| 18 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.161455 | -1.62311E-01 | -1.79179E-01 | 4.87115E-02 | -8.62775E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.71 | mm | 0.00684 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
