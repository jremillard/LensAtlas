# Telephoto lens, 7 elements, 292.9 mm, f/4

- lens: US4068929A/embodiment-iv
- source: US4068929A
- example: Embodiment IV, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 292.9
- f_number: 4
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "High speed focusing telephoto lens". It
has 7 elements with spherical surfaces only. The focal length is 292.9 mm at f/4, with a half field
of 4.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d6 | d9 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 292.9 | 4 | 4.2 | infinity | 85.19 | 5.59 | 111.504269 |
| 2 | not given | not given | not given | 5717.69 | 69.52 | 21.26 | 111.504747 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.583 | 21.42 | 1.43387 / 95.1 | element 1 |
| 2 | -174.706 | 14.61 | air |  |
| 3 | -144.791 | 4.03 | 1.7859 / 44.1 | element 2 |
| 4 | -1277.754 | 10.2 | air |  |
| 5 | 220.517 | 16.28 | 1.48749 / 70.1 | element 3 |
| 6 | -711.03 | d6 | air |  |
| 7 | 97.188 | 7 | 1.7 / 48 | element 4 |
| 8 | 334.272 | 1 | 1.7552 / 27.5 | element 5 |
| 9 | 141.938 | d9 | air |  |
| 10 | 72.375 | 4.5 | 1.72151 / 29.2 | element 6 |
| 11 | 137.114 | 1 | 1.6935 / 53.3 | element 7 |
| 12 | 46.221 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 292.9 | mm | 1.17 | printed | lens table of Embodiment IV in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 111.5 | mm | 0.446 | printed | lens table of Embodiment IV in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- For the second position the patent prints f = 286.5. The focal length of the table is 272.6 there,
  although the image lies where the patent says, so it means something else.
- The patent gives the second object position as 6000 mm from the image plane. The distance from
  surface 1 is calculated from it.
