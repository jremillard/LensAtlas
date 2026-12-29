# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65

- lens: US5283693A/embodiment-21
- source: US5283693A
- example: Embodiment 21, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 4
elements and 6 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.65. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 21.216 | 44.003958 |
| 2 | 49.5 | 5.2 | not given | 11.539 | 54.691019 |
| 3 | 68 | 5.65 | not given | 4.5 | 69.374331 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 487.322 | 1.5 | 1.7425 / 52.47 | element 1, asphere |
| 2 | 20.782 | 5.796 | air |  |
| 3 | -84.428 | 4.189 | 1.75 / 25.14 | element 2, asphere |
| 4 | -49.169 | d4 | air | asphere |
| 5 | 13.581 | 6.964 | 1.5817 / 69.75 | element 3, asphere |
| 6 | 123.215 | 5.45 | air | asphere |
| 7 | -157.005 | 5.8 | 1.8335 / 21 | element 4, asphere |
| 8 | 91.621 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.3996E-05 | -1.1664E-07 | 3.7841E-09 | -3.559E-11 | 1.6451E-13 |
| 3 | 0 | -1.1749E-04 | -3.9275E-07 | -4.2481E-09 | -3.5131E-11 | 2.9834E-15 |
| 4 | 0 | -9.1674E-05 | -5.2135E-08 | -3.7133E-09 | -2.4487E-13 | 1.5003E-13 |
| 5 | 0 | -2.5231E-06 | 2.4205E-07 | -2.0384E-09 | 1.1086E-11 | 2.1595E-14 |
| 6 | 0 | 5.5329E-06 | 2.2957E-07 | -1.3147E-09 | -2.3746E-11 | 1.7962E-13 |
| 7 | 0 | -8.8146E-05 | -4.1099E-07 | -4.0488E-09 | -4.7904E-11 | -5.2478E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
