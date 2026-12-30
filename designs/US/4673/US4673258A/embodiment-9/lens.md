# Zoom lens, 10 elements, 102 to 195 mm, f/5.6

- lens: US4673258A/embodiment-9
- source: US4673258A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 195
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 102 to 195 mm at f/5.6. The table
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

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 102 | 5.6 | not given | 3 | 19.5 | 34.929 | 36.472498 |
| 2 | 150 | 5.6 | not given | 25.471 | 9.7 | 16.59 | 64.611225 |
| 3 | 195 | 5.6 | not given | 46.424 | 3.5 | 1 | 86.401449 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.084 | 2 | 1.84666 / 23.88 | element 1 |
| 2 | 50.748 | 1 | air |  |
| 3 | 48.988 | 5 | 1.618 / 63.45 | element 2 |
| 4 | 390.051 | 0.2 | air |  |
| 5 | 54.975 | 2.5 | 1.618 / 63.45 | element 3 |
| 6 | 66.122 | d6 | air |  |
| 7 | -56.735 | 1.5 | 1.60311 / 60.74 | element 4 |
| 8 | 77.784 | 0.641 | air |  |
| 9 | 67.223 | 2 | 1.80518 / 25.43 | element 5 |
| 10 | 149.121 | d10 | air |  |
| 11 | -494.447 | 2.2 | 1.6228 / 56.98 | element 6 |
| 12 | -74.738 | 0.15 | air |  |
| 13 | 144.947 | 4 | 1.6228 / 56.98 | element 7 |
| 14 | -31.543 | 0.5 | air |  |
| 15 | -30.539 | 1.1 | 1.80518 / 25.43 | element 8 |
| 16 | -62.413 | d16 | air |  |
| 17 | -280.962 | 3.104 | 1.7569 / 31.79 | element 9 |
| 18 | -33.877 | 0.654 | air |  |
| 19 | -31.193 | 1.8 | 1.7725 / 49.77 | element 10 |
| 20 | 82.513 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
