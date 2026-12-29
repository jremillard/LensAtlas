# Zoom lens, 9 elements, 52.3 to 5.5 mm

- lens: US5268793A/embodiment-7
- source: US5268793A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.3 to 5.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
and 2 aspheric surfaces. The focal length is 52.3 to 5.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.3 | not given | not given | 24.446 | 1.5 | 8.7 | 1.5 | 6.311245 |
| 2 | 33 | not given | not given | 19.993 | 5.953 | 4.195 | 6.005 | 6.310472 |
| 3 | 5.5 | not given | not given | 1 | 24.946 | 7.121 | 3.079 | 6.309942 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.213 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 27.29 | 5.5 | 1.6968 / 56.47 | element 2 |
| 3 | 491.961 | 0.1 | air |  |
| 4 | 26.398 | 3 | 1.6968 / 56.47 | element 3 |
| 5 | 46.159 | d5 | air |  |
| 6 | 33.89 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 6.438 | 3 | air |  |
| 8 | -39.691 | 0.9 | 1.7725 / 49.77 | element 5 |
| 9 | 24.884 | 1 | air |  |
| 10 | 12.242 | 2 | 1.8335 / 21 | element 6 |
| 11 | 24.006 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 13.165 | 4 | 1.60311 / 60.74 | element 7 |
| 14 | -69.787 | 5.5 | air | asphere |
| 15 | 30.717 | 0.9 | 1.84666 / 23.82 | element 8 |
| 16 | 8.909 | 5 | 1.6968 / 56.47 | element 9 |
| 17 | -37.742 | d17 | air | asphere |
| 18 | infinity | 3 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | 9.0216E-05 | 5.6566E-07 | -3.6594E-08 | 1.0055E-09 | -9.6558E-12 |
| 17 | 0 | 4.0553E-05 | 6.7463E-06 | -6.7594E-07 | 3.35E-08 | -6.0599E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.3 | mm | 0.209 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 33 | mm | 0.132 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 5.5 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
