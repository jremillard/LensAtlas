# Zoom lens, 11 elements, 29 to 67.8 mm, f/3.6 to 4.6

- lens: US4810072A/example-3
- source: US4810072A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.8
- f_number: 3.6 to 4.6
- half_field_deg: 36.7 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 29 to 67.8 mm at f/3.6 to 4.6, with a half field of 36.7 to 17.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d19 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.7 | 30.479 | 0.167 | 2.15 | 36.194627 |
| 2 | 48.4 | not given | not given | 9.641 | 6.117 | 11.075 | 36.181813 |
| 3 | 67.8 | 4.6 | 17.7 | 0.728 | 12.068 | 20 | 36.168643 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.01 | 3.8 | 1.60311 / 60.7 | element 1 |
| 2 | -330.75 | 0.12 | air |  |
| 3 | 454.54 | 1.85 | 1.834 / 37.2 | element 2 |
| 4 | 20.54 | 6.45 | air |  |
| 5 | -176.85 | 1.5 | 1.7725 / 49.6 | element 3 |
| 6 | 63.28 | 2.22 | air |  |
| 7 | 37.82 | 3.5 | 1.84666 / 23.9 | element 4 |
| 8 | 364.99 | d8 | air |  |
| 9 | 38.75 | 3 | 1.6516 / 58.6 | element 5 |
| 10 | -1402.87 | 1.7 | air |  |
| 11 | infinity | 0.7 | air | stop |
| 12 | 26.09 | 3.6 | 1.60311 / 60.7 | element 6 |
| 13 | 68.02 | 0.12 | air |  |
| 14 | 20 | 4.3 | 1.51633 / 64.1 | element 7 |
| 15 | 36.83 | 1.43 | air |  |
| 16 | 725.62 | 2.94 | 1.84666 / 23.9 | element 8 |
| 17 | 16.34 | 2 | air |  |
| 18 | 68.26 | 2.8 | 1.7495 / 35.3 | element 9 |
| 19 | -43.49 | d19 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -72.22 | 1.3 | 1.72 / 43.7 | element 10 |
| 22 | 90.17 | 4.1 | 1.54072 / 47.2 | element 11 |
| 23 | -47.58 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 48.4 | mm | 0.194 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 67.8 | mm | 0.271 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
