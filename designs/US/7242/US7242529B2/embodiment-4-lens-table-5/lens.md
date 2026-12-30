# Zoom lens, 10 elements, 6.49 to 18.52 mm

- lens: US7242529B2/embodiment-4-lens-table-5
- source: US7242529B2
- example: Embodiment 4 lens table 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 18.52
- f_number: not given
- half_field_deg: 30.2 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 10 elements and 5 aspheric surfaces. The focal length is 6.49 to 18.52 mm, with a half field of
30.2 to 10.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | not given | 30.2 | 0.5 | 10.2 | 5.95 | 3.75 | 0.797833 |
| 2 | 14.33 | not given | 17.7 | 7.16 | 3.54 | 2.55 | 7.15 | 0.801747 |
| 3 | 18.52 | not given | 10.6 | 9 | 1.7 | 1.58 | 8.12 | 0.798571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.593 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 9.136 | 2.32 | air |  |
| 3 | infinity | 4.84 | 2.0033 / 28.3 |  |
| 4 | infinity | 4.84 | 2.0033 / 28.3 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 22.091 | 1.93 | 1.7725 / 49.6 | element 2 |
| 7 | -20.302 | d7 | air |  |
| 8 | -26.402 | 0.5 | 1.7725 / 49.6 | element 3 |
| 9 | 12.301 | 0.64 | air |  |
| 10 | -27.111 | 0.5 | 1.6968 / 55.5 | element 4 |
| 11 | 7.638 | 1.13 | 1.84666 / 23.8 | element 5 |
| 12 | 37.195 | d12 | air |  |
| 13 | infinity | 0.85 | air | stop |
| 14 | 9.709 | 1.69 | 1.58913 / 61.2 | element 6, asphere |
| 15 | -290.463 | d15 | air |  |
| 16 | 6.545 | 2.22 | 1.72916 / 54.7 | element 7 |
| 17 | 29.601 | 1.04 | 1.92286 / 20.9 | element 8 |
| 18 | 6.552 | 0.81 | air |  |
| 19 | 7.44 | 2.57 | 1.5247 / 56 | element 9, asphere |
| 20 | 21.276 | d20 | air | asphere |
| 21 | -9.324 | 3.97 | 1.5247 / 56 | element 10, asphere |
| 22 | -7.739 | 0.65 | air | asphere |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -1.4114E-04 | 1.0772E-06 | -6.7295E-08 | 0 |
| 19 | 0 | -1.2281E-04 | -2.3454E-05 | 8.7984E-07 | -1.4301E-08 |
| 20 | 0 | 1.3807E-03 | -3.2809E-05 | 3.9492E-06 | 0 |
| 21 | 0 | -2.0327E-03 | -7.0278E-05 | -5.4471E-06 | 1.1988E-07 |
| 22 | 0 | -1.5727E-03 | 6.9178E-06 | -2.5869E-07 | 5.4665E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | lens table of Embodiment 4 lens table 5 in text.md |
| f_2 | focal length | position 2 | 14.33 | mm | 0.0573 | printed | lens table of Embodiment 4 lens table 5 in text.md |
| f_3 | focal length | position 3 | 18.52 | mm | 0.0741 | printed | lens table of Embodiment 4 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
