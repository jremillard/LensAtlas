# Zoom lens, 9 elements, 51.5 to 97.5 mm, f/4.6

- lens: US4673258A/embodiment-14
- source: US4673258A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 97.5
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 9 elements with spherical surfaces only. The focal length is 51.5 to 97.5 mm at f/4.6. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 4.6 | not given | 3.5 | 9.5 | 16.423 | 36.401786 |
| 2 | 70 | 4.6 | not given | 12.757 | 5.5 | 13.278 | 43.545582 |
| 3 | 97.5 | 4.6 | not given | 25.974 | 2.5 | 1.5 | 58.323644 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.564 | 1.2 | 1.84666 / 23.88 | element 1 |
| 2 | 31.119 | 1 | air |  |
| 3 | 31.014 | 4.3 | 1.618 / 63.45 | element 2 |
| 4 | -3791.468 | d4 | air |  |
| 5 | -36.614 | 1 | 1.6228 / 56.98 | element 3 |
| 6 | 110.197 | 1.2 | air |  |
| 7 | -37.774 | 1 | 1.6228 / 56.98 | element 4 |
| 8 | 28.598 | 0.2 | air |  |
| 9 | 29.062 | 1.8 | 1.80518 / 25.43 | element 5 |
| 10 | 103.55 | d10 | air |  |
| 11 | 901.745 | 2.2 | 1.618 / 63.45 | element 6 |
| 12 | -33.503 | 0.1 | air |  |
| 13 | 52.12 | 4.5 | 1.618 / 63.45 | element 7 |
| 14 | -22.966 | 0.5 | air |  |
| 15 | -20.938 | 1.2 | 1.84666 / 23.88 | element 8 |
| 16 | -36.152 | d16 | air |  |
| 17 | 52.308 | 2 | 1.4952 / 79.74 | element 9 |
| 18 | 26.118 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 97.5 | mm | 0.39 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
