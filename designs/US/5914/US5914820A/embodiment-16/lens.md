# Zoom lens, 12 elements, 82.5 to 55 mm, f/3.02 to 2.5

- lens: US5914820A/embodiment-16
- source: US5914820A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 12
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

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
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

| position | focal length | F-number | half field (deg) | d6 | d12 | d25 |
|---|---|---|---|---|---|---|
| 1 | 82.5 | 3.02 | not given | 3 | 27.634 | 8.738604 |
| 2 | 65 | 2.69 | not given | 18.869 | 11.64 | 8.738696 |
| 3 | 55 | 2.5 | not given | 32.472 | 2.5 | 8.738691 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.353 | 4 | 1.618 / 63.39 | element 1 |
| 2 | 40.773 | 10.392 | air |  |
| 3 | 42.203 | 7 | 1.70055 / 30.11 | element 2 |
| 4 | 58.991 | 7.517 | air |  |
| 5 | 839.835 | 3 | 1.618 / 63.39 | element 3 |
| 6 | 141.92 | d6 | air |  |
| 7 | 68.935 | 5 | 1.618 / 63.39 | element 4 |
| 8 | -1402.564 | 0.5 | air |  |
| 9 | 82.107 | 3 | 1.80518 / 25.43 | element 5 |
| 10 | 40.768 | 2 | air |  |
| 11 | 50.572 | 7 | 1.618 / 63.39 | element 6 |
| 12 | -172.006 | d12 | air |  |
| 13 | 31.907 | 8 | 1.84666 / 23.82 | element 7 |
| 14 | 30.613 | 14 | air |  |
| 15 | -94.551 | 4 | 1.6815 / 36.64 | element 8 |
| 16 | 47.744 | 10 | air |  |
| 17 | 1274.275 | 4 | 1.80518 / 25.43 | element 9 |
| 18 | 107.683 | 12 | 1.6968 / 56.47 | element 10 |
| 19 | -75.076 | 0.5 | air |  |
| 20 | 82.235 | 12 | 1.618 / 63.39 | element 11 |
| 21 | -175.539 | 1 | air |  |
| 22 | 624.333 | 7 | 1.618 / 63.39 | element 12 |
| 23 | -285.428 | 5 | air |  |
| 24 | infinity | 40 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
