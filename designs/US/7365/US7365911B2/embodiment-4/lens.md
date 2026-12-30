# Zoom lens, 13 elements, 6.4 to 48.6 mm

- lens: US7365911B2/embodiment-4
- source: US7365911B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.4 to 48.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 13 elements and 6 aspheric surfaces. The focal length is 6.4 to 48.6 mm. The table gives 3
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

| position | focal length | F-number | half field (deg) | d9 | d14 | d16 | d20 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.4 | not given | not given | 0.6 | 16.604 | 8.01 | 5.971 | 2.289 | 0.616813 |
| 2 | 17.6 | not given | not given | 8.686 | 8.518 | 2.826 | 10.208 | 3.235 | 0.613675 |
| 3 | 48.6 | not given | not given | 15.204 | 2 | 0.7 | 4.468 | 11.102 | 0.612699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.009 | 0.6 | 1.80518 / 25.4 | element 1 |
| 2 | 21.761 | 2.75 | air |  |
| 3 | infinity | 13.3 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.4 | air |  |
| 5 | 54.847 | 0.5 | 1.80518 / 25.4 | element 2 |
| 6 | 29.83 | 2.31 | 1.497 / 81.6 | element 3 |
| 7 | -29.076 | 0.2 | air |  |
| 8 | 22.298 | 1.94 | 1.8061 / 40.9 | element 4 |
| 9 | -549.171 | d9 | air |  |
| 10 | -152.453 | 0.5 | 1.8061 / 40.9 | element 5 |
| 11 | 9.462 | 1.61 | air |  |
| 12 | -15.011 | 0.5 | 1.72916 / 54.7 | element 6 |
| 13 | 10.854 | 1.21 | 1.92286 / 20.9 | element 7 |
| 14 | 232.903 | d14 | air |  |
| 15 | 13.427 | 1.3 | 1.58913 / 61.2 | element 8, asphere |
| 16 | 60.851 | d16 | air |  |
| 17 | 7.701 | 2.9 | 1.48749 / 70.2 | element 9 |
| 18 | 18.359 | 2.95 | 1.80518 / 25.4 | element 10 |
| 19 | 6.223 | 2.9 | 1.58313 / 59.4 | element 11 |
| 20 | 57.297 | d20 | air | asphere |
| 21 | 14.357 | 2.5 | 1.607 / 27 | element 12, asphere |
| 22 | 5.627 | d22 | air | asphere |
| 23 | 9.216 | 2.3 | 1.5318 / 56.66 | element 13, asphere |
| 24 | -31.074 | 0.87 | air | asphere |
| 25 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -5.6512E-05 | -5.6604E-07 | 7.3281E-08 | -2.518E-09 |
| 20 | 4.7848 | 6.7809E-04 | 1.2186E-05 | -3.1637E-08 | 3.4212E-08 |
| 21 | 0 | -5.6187E-04 | -3.4494E-05 | 2.1728E-06 | -9.8922E-09 |
| 22 | 0 | -1.1485E-03 | -6.6794E-05 | 3.4933E-06 | -9.8922E-09 |
| 23 | 0 | -4.248E-04 | 4.4914E-05 | 3.6968E-08 | -9.8922E-09 |
| 24 | 0 | -9.6982E-04 | 1.0156E-04 | -7.7594E-07 | -3.4681E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 17.6 | mm | 0.0704 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 48.6 | mm | 0.194 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
