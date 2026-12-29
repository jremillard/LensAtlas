# Zoom lens, 11 elements, 72.5 to 48.3 mm, f/2.97 to 2.5

- lens: US5914820A/embodiment-20
- source: US5914820A
- example: Embodiment 20, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 48.3
- f_number: 2.97 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 72.5 to 48.3 mm at f/2.97 to 2.5. The table gives 3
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
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d24 |
|---|---|---|---|---|---|---|
| 1 | 72.5 | 2.97 | not given | 3 | 20.255 | 10.471128 |
| 2 | 59 | 2.67 | not given | 19.718 | 10.367 | 10.470774 |
| 3 | 48.3 | 2.5 | not given | 39.667 | 2.5 | 10.471138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1556.687 | 3 | 1.6968 / 56.47 | element 1 |
| 2 | 43.952 | 12 | air |  |
| 3 | 245.668 | 9.1 | 1.5834 / 30.23 | element 2 |
| 4 | -263.429 | d4 | air | asphere |
| 5 | 73.385 | 5 | 1.618 / 63.39 | element 3 |
| 6 | -1167.352 | 3 | air |  |
| 7 | 65.715 | 3 | 1.84666 / 23.82 | element 4 |
| 8 | 45.705 | 2 | air |  |
| 9 | 58.016 | 5 | 1.618 / 63.39 | element 5 |
| 10 | -249.272 | d10 | air |  |
| 11 | 36.07 | 6 | 1.71736 / 29.42 | element 6 |
| 12 | 145.958 | 2 | air |  |
| 13 | 602.177 | 3 | 1.7545 / 32.83 | element 7 |
| 14 | 30.657 | 14 | air |  |
| 15 | -407.953 | 4 | 1.84666 / 23.82 | element 8 |
| 16 | 55.298 | 10 | air | asphere |
| 17 | 210.544 | 7.5 | 1.5168 / 64.2 | element 9 |
| 18 | -72.462 | 0.1 | air |  |
| 19 | 232.26 | 7 | 1.5168 / 64.2 | element 10 |
| 20 | -96.967 | 0.1 | air |  |
| 21 | 66.285 | 8.5 | 1.5168 / 64.2 | element 11 |
| 22 | 1665.917 | 5 | air |  |
| 23 | infinity | 40 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.1319E-06 | 1.2489E-10 | -4.7125E-13 |
| 16 | 0 | -9.6751E-07 | -7.2732E-10 | -6.3656E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Embodiment 20 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 20 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
