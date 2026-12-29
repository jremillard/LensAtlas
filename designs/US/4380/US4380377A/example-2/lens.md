# Zoom lens, 13 elements, 70.08 to 204.45 mm, f/4

- lens: US4380377A/example-2
- source: US4380377A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70.08 to 204.45
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 70.08 to 204.45 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 70.08 | 4 | not given | 0.59 | 34.13 | 18.83 | 42.46384 |
| 2 | 136.57 | 4 | not given | 32.92 | 17.63 | 3.01 | 42.447372 |
| 3 | 204.45 | 4 | not given | 44.24 | 0.77 | 8.55 | 42.438078 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.085 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 74.284 | 6.33 | 1.61272 / 58.7 | element 2 |
| 3 | -600.585 | 0.2 | air |  |
| 4 | 92.882 | 4.63 | 1.61272 / 58.7 | element 3 |
| 5 | 1834.33 | d5 | air |  |
| 6 | 674.462 | 1.5 | 1.713 / 53.9 | element 4 |
| 7 | 41.276 | 4.2 | air |  |
| 8 | -48.238 | 1.5 | 1.713 / 53.9 | element 5 |
| 9 | 37.326 | 3.9 | 1.80518 / 25.4 | element 6 |
| 10 | 6553.094 | d10 | air |  |
| 11 | 102.552 | 5.07 | 1.51633 / 64.1 | element 7 |
| 12 | -34.933 | 1.5 | 1.7552 / 27.5 | element 8 |
| 13 | -60.262 | d13 | air |  |
| 14 | 34.997 | 4 | 1.51633 / 64.1 | element 9 |
| 15 | 122.331 | 0.2 | air |  |
| 16 | 43.163 | 3 | 1.51633 / 64.1 | element 10 |
| 17 | 92.608 | 7.25 | air |  |
| 18 | -838.758 | 1.5 | 1.80518 / 25.4 | element 11 |
| 19 | 109.555 | 38.64 | air |  |
| 20 | -18.256 | 1.5 | 1.7725 / 49.6 | element 12 |
| 21 | -28.964 | 0.15 | air |  |
| 22 | 77.498 | 3 | 1.5927 / 35.3 | element 13 |
| 23 | -310.218 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.08 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 136.57 | mm | 0.546 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 204.45 | mm | 0.818 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
