# Zoom lens, 10 elements, 82.5 to 55 mm, f/3.02 to 2.5

- lens: US5914820A/embodiment-15
- source: US5914820A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.5 to 55
- f_number: 3.02 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 82.5 to 55 mm at f/3.02 to 2.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 82.5 | 3.02 | not given | 2 | 27.781 | 9.859462 |
| 2 | 65 | 2.69 | not given | 17.471 | 11.375 | 9.858075 |
| 3 | 55 | 2.5 | not given | 30.732 | 2 | 9.857413 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 676.585 | 4 | 1.618 / 63.39 | element 1 |
| 2 | 45.769 | 11.163 | air |  |
| 3 | 44.004 | 4 | 1.84666 / 23.82 | element 2 |
| 4 | 50.24 | d4 | air |  |
| 5 | 62.527 | 5 | 1.618 / 63.39 | element 3 |
| 6 | 754.256 | 0.5 | air |  |
| 7 | 82.261 | 3 | 1.80518 / 25.43 | element 4 |
| 8 | 41.588 | 2 | air |  |
| 9 | 54.541 | 7 | 1.618 / 63.39 | element 5 |
| 10 | -137.617 | d10 | air |  |
| 11 | 33.19 | 8 | 1.84666 / 23.82 | element 6 |
| 12 | 32.84 | 14 | air |  |
| 13 | -103.203 | 4 | 1.6815 / 36.64 | element 7 |
| 14 | 45.848 | 10 | air |  |
| 15 | 5254.861 | 4 | 1.80518 / 25.43 | element 8 |
| 16 | 93.889 | 12 | 1.6968 / 56.47 | element 9 |
| 17 | -63.501 | 0.5 | air |  |
| 18 | 68.713 | 16 | 1.618 / 63.39 | element 10 |
| 19 | -170.704 | 5 | air |  |
| 20 | infinity | 40 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
