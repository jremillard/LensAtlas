# Telephoto lens, 7 elements, 286.3 to 272.5 mm, f/4

- lens: US4068929A/embodiment-i
- source: US4068929A
- example: Embodiment I, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 286.3 to 272.5
- f_number: 4
- half_field_deg: 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "High speed focusing telephoto lens". It
has 7 elements with spherical surfaces only. The focal length is 286.3 to 272.5 mm at f/4, with a
half field of 4.3 degrees. The table gives 2 positions.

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
| 1 | 286.3 | 4 | 4.3 | infinity | 73.26 | 0.97 | 100.596285 |
| 2 | 272.5 | not given | not given | 5740.13 | 71.24 | 2.99 | 100.594045 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.622 | 26.63 | 1.43387 / 95.1 | element 1 |
| 2 | -175.716 | 13.88 | air |  |
| 3 | -139.524 | 5.92 | 1.7859 / 44.1 | element 2 |
| 4 | 2217.866 | 9.9 | air |  |
| 5 | 166.212 | 15.84 | 1.48749 / 70.1 | element 3 |
| 6 | -1016.657 | d6 | air |  |
| 7 | 41.348 | 5.5 | 1.7 / 56.3 | element 4 |
| 8 | -151.406 | 0.97 | air |  |
| 9 | -130.593 | 1 | 1.72151 / 29.2 | element 5 |
| 10 | 178.858 | d10 | air |  |
| 11 | 300.489 | 4.5 | 1.72151 / 29.2 | element 6 |
| 12 | -51.557 | 1 | 1.6935 / 53.3 | element 7 |
| 13 | 31.571 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 286.3 | mm | 1.15 | printed | lens table of Embodiment I in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 100.5 | mm | 0.402 | printed | lens table of Embodiment I in text.md |

## Printed but not compared

- The focal length of the rear group fb: -53.1.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is focused on an object 6,000 in front of the image plane, as printed. The object
  distance from surface 1 is calculated from that.
- The patent prints a focal length of 272.5 for position 2. The table gives 259.9; the printed image
  distance, 100.5, is right.
