# Zoom lens, 7 elements, 8.12 to 22.94 mm

- lens: US7215484B2/embodiment-3
- source: US7215484B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.12 to 22.94
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 7 elements and 4
aspheric surfaces. The focal length is 8.12 to 22.94 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 8.12 | not given | not given | 15.482 | 7.397 | 4.518 | 0.636287 |
| 2 | 13.64 | not given | not given | 6.656 | 13.467 | 4.024 | 0.606518 |
| 3 | 22.94 | not given | not given | 2.1 | 23.697 | 1.69 | 0.509503 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.794 | 0.95 | 1.816 / 46.6 | element 1 |
| 2 | 6.764 | 2.4 | air | asphere |
| 3 | 10.97 | 1.76 | 1.84666 / 23.8 | element 2 |
| 4 | 23.614 | d4 | air |  |
| 5 | 7.702 | 1.5 | 1.6935 / 53.2 | element 3, asphere |
| 6 | -200 | 0.55 | 1.60342 / 38 | element 4 |
| 7 | 5.275 | 2.2 | 1.72916 / 54.7 | element 5 |
| 8 | -37.04 | 0.2 | air |  |
| 9 | 9.27 | 0.6 | 1.71736 / 29.5 | element 6 |
| 10 | 4.352 | d10 | air |  |
| 11 | 26.04 | 1.55 | 1.6935 / 53.2 | element 7, asphere |
| 12 | -47.694 | d12 | air | asphere |
| 13 | infinity | 0.4 | 1.5488 / 67 |  |
| 14 | infinity | 0.39 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.1546E-04 | -3.7573E-06 | -3.4241E-09 | -3.1421E-09 |
| 5 | 0 | -3.8548E-04 | -3.4542E-06 | -1.3573E-07 | -9.1906E-11 |
| 11 | 0 | 6.8682E-05 | 1.8063E-06 | -5.0041E-07 | -7.4438E-10 |
| 12 | 0 | 7.5954E-05 | 2.0008E-06 | -6.9394E-07 | 4.3396E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.12 | mm | 0.0325 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 13.64 | mm | 0.0546 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 22.94 | mm | 0.0918 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
