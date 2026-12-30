# Zoom lens, 9 elements, 51.5 to 97.5 mm, f/4.6 to 5.7

- lens: US4673258A/embodiment-15
- source: US4673258A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 97.5
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 9 elements with spherical surfaces only. The focal length is 51.5 to 97.5 mm at f/4.6 to 5.7.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 4.6 | not given | 3 | 9.5 | 15.391 | 36.499765 |
| 2 | 70 | not given | not given | 12.5 | 5.8 | 11.334 | 44.256443 |
| 3 | 97.5 | 5.7 | not given | 24.456 | 2.5 | 1.5 | 57.388321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.893 | 1.2 | 1.84666 / 23.88 | element 1 |
| 2 | 28.511 | 1 | air |  |
| 3 | 28.685 | 4.5 | 1.618 / 63.45 | element 2 |
| 4 | -5566.066 | d4 | air |  |
| 5 | -29.247 | 1 | 1.6968 / 56.47 | element 3 |
| 6 | 57.395 | 0.8 | air |  |
| 7 | -99.732 | 1.022 | 1.6968 / 56.47 | element 4 |
| 8 | 38.949 | 0.2 | air |  |
| 9 | 33.188 | 2.2 | 1.80518 / 25.43 | element 5 |
| 10 | 165.045 | d10 | air |  |
| 11 | -544.093 | 2.5 | 1.60311 / 60.74 | element 6 |
| 12 | -30.05 | 0.1 | air |  |
| 13 | 44.169 | 4 | 1.6228 / 56.98 | element 7 |
| 14 | -20.784 | 0.5 | air |  |
| 15 | -19.569 | 1 | 1.80518 / 25.43 | element 8 |
| 16 | -42.077 | d16 | air |  |
| 17 | 76.197 | 2 | 1.4952 / 79.74 | element 9 |
| 18 | 27.219 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 97.5 | mm | 0.39 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
