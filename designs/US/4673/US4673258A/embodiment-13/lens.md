# Zoom lens, 10 elements, 76.5 to 147 mm, f/4.6

- lens: US4673258A/embodiment-13
- source: US4673258A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.5 to 147
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system". It
has 10 elements with spherical surfaces only. The focal length is 76.5 to 147 mm at f/4.6. The table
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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 4.6 | not given | 4.3 | 20.406 | 25.083 | 36.496951 |
| 2 | 100 | 4.6 | not given | 20.373 | 13.716 | 15.7 | 52.567374 |
| 3 | 147 | 4.6 | not given | 45.789 | 2.5 | 1.5 | 77.979981 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.502 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 41.451 | 1 | air |  |
| 3 | 41.809 | 4.5 | 1.6783 / 48.97 | element 2 |
| 4 | 1721.169 | d4 | air |  |
| 5 | -29.82 | 1.4 | 1.689 / 49.43 | element 3 |
| 6 | 68.435 | 1.88 | air |  |
| 7 | -53.694 | 1.544 | 1.5231 / 50.95 | element 4 |
| 8 | 303.103 | 0.25 | air |  |
| 9 | 99.882 | 3.5 | 1.807 / 39.71 | element 5 |
| 10 | -35.187 | d10 | air |  |
| 11 | -409.073 | 2.5 | 1.4952 / 79.74 | element 6 |
| 12 | -53.69 | 0.12 | air |  |
| 13 | 83.235 | 4.8 | 1.51728 / 69.43 | element 7 |
| 14 | -32.629 | 0.6 | air |  |
| 15 | -31.839 | 1.5 | 1.84666 / 23.83 | element 8 |
| 16 | -54.717 | d16 | air |  |
| 17 | -282.303 | 3.3 | 1.67339 / 29.25 | element 9 |
| 18 | -47.153 | 1.8 | 1.6779 / 53.38 | element 10 |
| 19 | 58.792 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
