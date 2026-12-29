# Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-24
- source: US5257135A
- example: Embodiment 24, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 9
elements and 10 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 0.89 | 13.375 | 3.415 | 35.575039 |
| 2 | 50 | 4.9 | not given | 18.88 | 7.188 | 10.602 | 35.573825 |
| 3 | 82.5 | 5.8 | not given | 35.822 | 3 | 15.79 | 35.572069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.298 | 1.7 | 1.84666 / 23.82 | element 1, asphere |
| 2 | 51 | 7.7 | 1.67 / 57.07 | element 2 |
| 3 | 416.63 | 0.1 | air |  |
| 4 | 36.191 | 4 | 1.7725 / 49.77 | element 3 |
| 5 | 39.138 | d5 | air |  |
| 6 | 24.723 | 2.5 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 10.318 | 7 | air |  |
| 8 | 344.188 | 2 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 20.88 | 1.5 | air | asphere |
| 10 | 35.553 | 2 | 1.80518 / 25.43 | element 6, asphere |
| 11 | 164.904 | d11 | air | asphere |
| 12 | infinity | 1 | air | stop |
| 13 | 13.625 | 8 | 1.4931 / 83.58 | element 7, asphere |
| 14 | -20.689 | 1 | air | asphere |
| 15 | 26.846 | 2.868 | 1.84666 / 23.83 | element 8, asphere |
| 16 | 16.899 | d16 | air |  |
| 17 | 18491.12 | 2 | 1.7725 / 49.77 | element 9, asphere |
| 18 | 153.213 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -5.808E-06 | -4.787E-07 | -1.3509E-09 | 2.474E-11 | 1.9251E-13 |
| 6 | 0 | -2.3949E-05 | -4.787E-07 | -1.3509E-09 | 2.474E-11 | 1.9251E-13 |
| 8 | 0 | -1.259E-05 | -4.8651E-07 | -1.1668E-09 | 1.0657E-11 | 1.2705E-13 |
| 9 | 0 | 3.1512E-06 | -1.0468E-08 | -9.4901E-11 | -6.6189E-13 | -3.5532E-15 |
| 10 | 0 | 3.4334E-05 | 1.0817E-07 | 5.7438E-10 | -1.69516E-12 | 2.6774E-13 |
| 11 | 0 | -2.6294E-05 | -2.2057E-07 | -1.7526E-09 | 1.8059E-12 | 1.9316E-13 |
| 13 | 0 | -3.1987E-05 | -1.7876E-07 | -1.075E-10 | -1.075E-11 | -7.9336E-14 |
| 14 | 0 | 3.2418E-05 | 6.419E-08 | -1.7002E-09 | -3.3892E-11 | -2.9127E-13 |
| 15 | 0 | -4.4937E-05 | -2.0549E-07 | -4.9906E-09 | -1.3284E-11 | 8.1384E-14 |
| 17 | 0 | -2.2832E-07 | -3.7973E-09 | 1.2261E-10 | 1.0657E-11 | 1.2705E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 24 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 24 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
