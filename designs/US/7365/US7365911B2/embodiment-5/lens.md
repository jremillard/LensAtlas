# Zoom lens, 12 elements, 6.49 to 43.16 mm

- lens: US7365911B2/embodiment-5
- source: US7365911B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 43.16
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 12 elements and 6 aspheric surfaces. The focal length is 6.49 to 43.16 mm. The table gives 3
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

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d19 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | not given | not given | 0.7 | 14.32 | 7.32 | 3.718 | 4.922 | 0.604042 |
| 2 | 14.46 | not given | not given | 6.86 | 8.16 | 4.06 | 6.325 | 5.575 | 0.601748 |
| 3 | 43.16 | not given | not given | 13.02 | 2 | 0.8 | 4.986 | 10.174 | 0.590318 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.7 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 18.216 | 2.1 | air |  |
| 3 | infinity | 11.6 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 44.729 | 1.88 | 1.497 / 81.6 | element 2 |
| 6 | -25.55 | 0.2 | air |  |
| 7 | 17.973 | 1.71 | 1.72916 / 54.7 | element 3 |
| 8 | 251.466 | d8 | air |  |
| 9 | -116 | 0.5 | 1.7859 / 44.2 | element 4 |
| 10 | 8.029 | 1.24 | air |  |
| 11 | -14.6 | 0.5 | 1.72916 / 54.7 | element 5 |
| 12 | 8.96 | 1.15 | 1.92286 / 20.9 | element 6 |
| 13 | 63.08 | d13 | air |  |
| 14 | 11.3 | 1.4 | 1.58313 / 59.4 | element 7, asphere |
| 15 | 64.361 | d15 | air |  |
| 16 | 9.07 | 1.23 | 1.48749 / 70.2 | element 8 |
| 17 | 12.915 | 2.72 | 1.84666 / 23.8 | element 9 |
| 18 | 6.168 | 4 | 1.58913 / 61.25 | element 10 |
| 19 | -32.892 | d19 | air | asphere |
| 20 | -98.928 | 2.5 | 1.607 / 27 | element 11, asphere |
| 21 | 11.552 | d21 | air | asphere |
| 22 | 15.315 | 2.5 | 1.525 / 56 | element 12, asphere |
| 23 | -31.24 | 0.7 | air | asphere |
| 24 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.9 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -1.0151E-04 | 2.9427E-07 | -6.1442E-08 | 3.5164E-09 | 0 |
| 19 | 0 | 3.9845E-04 | 6.5552E-07 | -1.0875E-07 | 1.5572E-08 | 0 |
| 20 | 0 | -1.7899E-04 | -2.6901E-05 | 1.9058E-06 | 4.5581E-08 | 0 |
| 21 | 0 | -2.7435E-04 | -1.0766E-05 | 4.4548E-07 | 1.381E-07 | 0 |
| 22 | 0 | -1.2055E-03 | 7.8733E-05 | -6.451E-06 | 2.6289E-07 | -8.6908E-09 |
| 23 | 0 | -1.9168E-03 | 1.4866E-04 | -6.6183E-06 | 6.0755E-09 | 1.5276E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 14.46 | mm | 0.0578 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 43.16 | mm | 0.173 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
