# Zoom lens, 10 elements, 6.25 to 17.94 mm

- lens: US7242529B2/embodiment-2
- source: US7242529B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.25 to 17.94
- f_number: not given
- half_field_deg: 31.3 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 10 elements and 5 aspheric surfaces. The focal length is 6.25 to 17.94 mm, with a half field of
31.3 to 11 degrees. The table gives 3 positions.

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
| 1 | 6.25 | not given | 31.3 | 0.5 | 9.11 | 5.68 | 5.31 | 1.310148 |
| 2 | 11.17 | not given | 17.5 | 4.97 | 4.64 | 3.23 | 7.75 | 1.316545 |
| 3 | 17.94 | not given | 11 | 8.61 | 1 | 2.48 | 8.5 | 1.322437 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.6 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 9.785 | 1.92 | air |  |
| 3 | infinity | 4.94 | 1.84666 / 23.8 |  |
| 4 | infinity | 4.94 | 1.84666 / 23.8 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 17.899 | 2.15 | 1.7432 / 49.3 | element 2 |
| 7 | -18.217 | d7 | air | asphere |
| 8 | 26.085 | 0.5 | 1.7725 / 49.6 | element 3 |
| 9 | 8.399 | 1.07 | air |  |
| 10 | -8.94 | 0.5 | 1.6968 / 55.5 | element 4 |
| 11 | 12.82 | 1 | 1.84666 / 23.8 | element 5 |
| 12 | -126.011 | d12 | air |  |
| 13 | infinity | 0.852 | air | stop |
| 14 | 19.551 | 1.04 | 1.8061 / 40.9 | element 6 |
| 15 | -179.069 | d15 | air |  |
| 16 | 8.124 | 4 | 1.72916 / 54.7 | element 7 |
| 17 | -30.317 | 2.64 | 1.92286 / 20.9 | element 8 |
| 18 | 10.154 | 0.89 | air |  |
| 19 | 5.802 | 1.2 | 1.5247 / 56 | element 9, asphere |
| 20 | 8.546 | d20 | air | asphere |
| 21 | 11.212 | 2.17 | 1.5247 / 56 | element 10, asphere |
| 22 | 40.698 | 0.93 | air | asphere |
| 23 | infinity | 0.85 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 5.679E-05 | -3.6862E-07 | 6.2781E-09 |
| 19 | 0 | 4.2158E-04 | 6.4306E-05 | -4.263E-06 |
| 20 | 0 | 2.1373E-03 | 1.2709E-04 | -5.4797E-06 |
| 21 | 0 | -8.469E-05 | 8.931E-06 | -6.5207E-07 |
| 22 | 0 | 2.7739E-06 | -2.5641E-06 | -8.241E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.25 | mm | 0.025 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 11.17 | mm | 0.0447 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 17.94 | mm | 0.0718 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
