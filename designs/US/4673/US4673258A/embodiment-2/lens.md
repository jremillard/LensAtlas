# Zoom lens, 9 elements, 76.5 to 147 mm, f/4.5

- lens: US4673258A/embodiment-2
- source: US4673258A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.5 to 147
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 9 elements with spherical surfaces only. The focal length is 76.5 to 147 mm at f/4.5. The table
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 4.5 | not given | 4.5 | 21.304 | 15.631 | 37.121293 |
| 2 | 100 | 4.5 | not given | 16.948 | 14.172 | 10.315 | 49.571435 |
| 3 | 147 | 4.5 | not given | 37.935 | 2 | 1.5 | 70.560566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.744 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 39.075 | 1 | air |  |
| 3 | 40.214 | 4.5 | 1.6968 / 56.47 | element 2 |
| 4 | 408.048 | d4 | air |  |
| 5 | -47.181 | 1.4 | 1.5168 / 64.12 | element 3 |
| 6 | 47.901 | 0.719 | air |  |
| 7 | 57.197 | 2.2 | 1.80518 / 25.43 | element 4 |
| 8 | 165.966 | d8 | air |  |
| 9 | 71.878 | 1.2 | 1.84666 / 23.88 | element 5 |
| 10 | 28.332 | 0.6 | air |  |
| 11 | 29.805 | 4.8 | 1.62299 / 58.06 | element 6 |
| 12 | -47.329 | 0.12 | air |  |
| 13 | 58.561 | 3 | 1.62041 / 60.29 | element 7 |
| 14 | -6894.643 | d14 | air |  |
| 15 | -122.813 | 3.3 | 1.7552 / 27.51 | element 8 |
| 16 | -27.557 | 1.8 | 1.689 / 49.43 | element 9 |
| 17 | 37.534 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
