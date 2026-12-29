# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4310221A/embodiment-1
- source: US4310221A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Variable soft-focus lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
12.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 12.2 | 6.5 | 72.906705 |
| 2 | not given | not given | not given | 11.5 | 58.358811 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.682 | 5.5 | 1.51633 / 64.1 | element 1 |
| 2 | 112.327 | 0.15 | air |  |
| 3 | 46.906 | 7 | 1.7725 / 49.6 | element 2 |
| 4 | -88.965 | 2 | 1.68893 / 31.1 | element 3 |
| 5 | 64.49 | d5 | air |  |
| 6 | -89.435 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 29.84 | 9.38 | air |  |
| 8 | 150.944 | 1.5 | 1.66998 / 39.3 | element 5 |
| 9 | 33.18 | 7 | 1.7725 / 49.6 | element 6 |
| 10 | -64.358 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 1 is the ordinary state, position 2 the soft-focus state. All other numbers are printed
  for the first.
