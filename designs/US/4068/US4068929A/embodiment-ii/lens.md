# Telephoto lens, 7 elements, 293.9 mm, f/4

- lens: US4068929A/embodiment-ii
- source: US4068929A
- example: Embodiment II, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 293.9
- f_number: 4
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "High speed focusing telephoto lens". It
has 7 elements with spherical surfaces only. The focal length is 293.9 mm at f/4, with a half field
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

| position | focal length | F-number | half field (deg) | object distance | d6 | d10 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 293.9 | 4 | 4.2 | infinity | 70.24 | 1.25 | 104.410218 |
| 2 | not given | not given | not given | 5739.76 | 67.63 | 3.86 | 104.381269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.802 | 25.54 | 1.43387 / 95.1 | element 1 |
| 2 | -176.087 | 13.92 | air |  |
| 3 | -139.762 | 6.06 | 1.7859 / 44.1 | element 2 |
| 4 | 2509.67 | 10.11 | air |  |
| 5 | 159.176 | 15.7 | 1.48749 / 70.1 | element 3 |
| 6 | -995.393 | d6 | air |  |
| 7 | 43.254 | 5.5 | 1.7 / 55.3 | element 4 |
| 8 | -149.054 | 1 | air |  |
| 9 | -128.438 | 1 | 1.72151 / 29.2 | element 5 |
| 10 | 122.084 | d10 | air |  |
| 11 | 191.375 | 4.5 | 1.72151 / 29.2 | element 6 |
| 12 | -51.161 | 1 | 1.6935 / 53.3 | element 7 |
| 13 | 33.122 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 293.9 | mm | 1.18 | printed | lens table of Embodiment II in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 104.42 | mm | 0.418 | printed | lens table of Embodiment II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- For the second position the patent prints f = 280. The focal length of the table is 266.5 there,
  although the image lies where the patent says, so it means something else.
- The patent gives the second object position as 6000 mm from the image plane. The distance from
  surface 1 is calculated from it.
