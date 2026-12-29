# Zoom lens, 10 elements, 36.21 to 130.51 mm, f/3.6 to 8.1

- lens: US5289317A/example-14
- source: US5289317A
- example: Example 14, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.21 to 130.51
- f_number: 3.6 to 8.1
- half_field_deg: 30.85 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.21 to 130.51 mm at f/3.6 to 8.1, with a half field
of 30.85 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.21 | 3.6 | 30.85 | 25.18 | 8.83 | 10.208855 |
| 2 | 73.39 | not given | not given | 11.46 | 1.88 | 38.724918 |
| 3 | 130.51 | 8.1 | 9.4 | 0.85 | 0.47 | 72.571026 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.65 | 1.75 | 1.7725 / 49.6 | element 1 |
| 2 | 28.49 | 2.1 | air |  |
| 3 | 30.18 | 4.41 | 1.58347 / 29.8 | element 2 |
| 4 | 1023.82 | d4 | air |  |
| 5 | 49.55 | 2.37 | 1.51633 / 64.1 | element 3 |
| 6 | -193.6 | 0.19 | air |  |
| 7 | 28.86 | 5.57 | 1.57135 / 53 | element 4 |
| 8 | -26.28 | 1.37 | 1.84666 / 23.9 | element 5 |
| 9 | -333.68 | 4.34 | air |  |
| 10 | infinity | 6.32 | air | stop |
| 11 | 71.21 | 1.33 | 1.834 / 37.2 | element 6 |
| 12 | 22.22 | 0.37 | air |  |
| 13 | 29.49 | 2.78 | 1.68893 / 31.1 | element 7 |
| 14 | -47.57 | d14 | air |  |
| 15 | 88.47 | 3.03 | 1.59551 / 39.2 | element 8 |
| 16 | -36.86 | 3.29 | air |  |
| 17 | -37.03 | 1.3 | 1.834 / 37.2 | element 9 |
| 18 | 57.48 | 4.8 | air |  |
| 19 | -16.51 | 1.5 | 1.62299 / 58.1 | element 10 |
| 20 | -36.22 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.21 | mm | 0.145 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 73.39 | mm | 0.294 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 130.51 | mm | 0.522 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
