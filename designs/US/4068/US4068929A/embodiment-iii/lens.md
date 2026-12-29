# Telephoto lens, 7 elements, 293.1 mm, f/4

- lens: US4068929A/embodiment-iii
- source: US4068929A
- example: Embodiment III, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 293.1
- f_number: 4
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "High speed focusing telephoto lens". It
has 7 elements with spherical surfaces only. The focal length is 293.1 mm at f/4, with a half field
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
| 1 | 293.1 | 4 | 4.2 | infinity | 86.52 | 3.87 | 110.762907 |
| 2 | not given | not given | not given | 5720.04 | 77.23 | 13.16 | 110.772069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.43 | 21.42 | 1.43387 / 95.1 | element 1 |
| 2 | -174.505 | 14.5 | air |  |
| 3 | -144.731 | 4.03 | 1.7859 / 44.1 | element 2 |
| 4 | -1246.09 | 10.18 | air |  |
| 5 | 220.65 | 16.18 | 1.48749 / 70.1 | element 3 |
| 6 | -735.114 | d6 | air |  |
| 7 | 73.523 | 6 | 1.7 / 50.3 | element 4 |
| 8 | 468.658 | 1 | 1.7552 / 27.5 | element 5 |
| 9 | 122.354 | d9 | air |  |
| 10 | 82.086 | 4.5 | 1.72151 / 29.2 | element 6 |
| 11 | 385.82 | 1 | 1.6935 / 53.3 | element 7 |
| 12 | 43.986 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 293.1 | mm | 1.17 | printed | lens table of Embodiment III in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 110.76 | mm | 0.443 | printed | lens table of Embodiment III in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- For the second position the patent prints f = 284.8. The focal length of the table is 271.0 there,
  although the image lies where the patent says, so it means something else.
- The patent gives the second object position as 6000 mm from the image plane. The distance from
  surface 1 is calculated from it.
