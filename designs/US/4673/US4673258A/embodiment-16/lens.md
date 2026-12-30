# Zoom lens, 10 elements, 51.5 to 97.5 mm, f/4.6

- lens: US4673258A/embodiment-16
- source: US4673258A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 10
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
has 10 elements with spherical surfaces only. The focal length is 51.5 to 97.5 mm at f/4.6. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 4.6 | not given | 3.5 | 9.5 | 12.25 | 35.983192 |
| 2 | 70 | 4.6 | not given | 13.333 | 5.6 | 8.671 | 43.461041 |
| 3 | 97.5 | 4.6 | not given | 25.852 | 2.5 | 1.5 | 53.732879 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.368 | 1.2 | 1.84666 / 23.88 | element 1 |
| 2 | 27.753 | 1 | air |  |
| 3 | 27.88 | 4.3 | 1.618 / 63.45 | element 2 |
| 4 | 976.581 | d4 | air |  |
| 5 | -26.558 | 1 | 1.744 / 44.93 | element 3 |
| 6 | 40.048 | 1.3 | air |  |
| 7 | -41.753 | 1.118 | 1.66892 / 45.01 | element 4 |
| 8 | 55.677 | 0.2 | air |  |
| 9 | 43.599 | 2 | 1.80518 / 25.43 | element 5 |
| 10 | -49.149 | d10 | air |  |
| 11 | -4144.386 | 2.2 | 1.618 / 63.45 | element 6 |
| 12 | -31.332 | 0.1 | air |  |
| 13 | 45.732 | 4.5 | 1.618 / 63.45 | element 7 |
| 14 | -20.823 | 0.5 | air |  |
| 15 | -19.513 | 1.2 | 1.84666 / 23.88 | element 8 |
| 16 | -38.552 | d16 | air |  |
| 17 | 187.848 | 2.2 | 1.61293 / 37.01 | element 9 |
| 18 | -111.081 | 1.2 | 1.62041 / 60.29 | element 10 |
| 19 | 29.773 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 97.5 | mm | 0.39 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
