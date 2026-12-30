# Zoom lens, 11 elements, 6.41 to 30.4 mm

- lens: US7365911B2/embodiment-6
- source: US7365911B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.41 to 30.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 4 aspheric surfaces. The focal length is 6.41 to 30.4 mm. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.41 | not given | not given | 0.6 | 11.258 | 7.255 | 6.224 | 2.5 | 0.606628 |
| 2 | 13.9 | not given | not given | 5.73 | 6.128 | 4.087 | 5.73 | 6.163 | 0.584493 |
| 3 | 30.4 | not given | not given | 9.858 | 2 | 0.7 | 1.565 | 13.714 | 0.620259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.277 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 16.919 | 2.11 | air |  |
| 3 | infinity | 12.29 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 37.906 | 2.09 | 1.497 / 81.6 | element 2 |
| 6 | -21.81 | 0.2 | air |  |
| 7 | 16.823 | 1.51 | 1.66672 / 48.3 | element 3 |
| 8 | 138.932 | d8 | air |  |
| 9 | -57.041 | 0.5 | 1.7725 / 49.6 | element 4 |
| 10 | 10.172 | 0.96 | air |  |
| 11 | -25.719 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 7.756 | 1.29 | 1.92286 / 20.9 | element 6 |
| 13 | 26.436 | d13 | air |  |
| 14 | 8.664 | 1.12 | 1.58913 / 61.2 | element 7, asphere |
| 15 | 21.284 | d15 | air |  |
| 16 | 6.705 | 1.35 | 1.497 / 81.6 | element 8 |
| 17 | 11.939 | 2.65 | 1.84666 / 23.8 | element 9 |
| 18 | 5.04 | 2.62 | 1.58913 / 61.2 | element 10 |
| 19 | -214.4 | d19 | air | asphere |
| 20 | 13.291 | 1.2 | 1.525 / 56 | element 11, asphere |
| 21 | 8.031 | d21 | air | asphere |
| 22 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -1.9059E-04 | -3.3944E-06 | 6.6947E-07 | -4.0514E-08 |
| 19 | 0 | 8.6687E-04 | 2.7388E-05 | -9.373E-07 | 8.113E-08 |
| 20 | 0 | -7.5464E-05 | 1.1641E-05 | -2.3219E-06 | -3.6095E-08 |
| 21 | 0 | -2.6893E-05 | 2.3259E-05 | -2.667E-06 | -8.7901E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41 | mm | 0.0256 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 13.9 | mm | 0.0556 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 30.4 | mm | 0.122 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
