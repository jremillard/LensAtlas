# Zoom lens, 10 elements, 8.24 to 23.47 mm, f/2 to 2.8

- lens: US4991942A/example-5
- source: US4991942A
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.24 to 23.47
- f_number: 2 to 2.8
- half_field_deg: 25.9 to 9.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 8.24 to 23.47 mm at f/2 to 2.8, with a half field of 25.9 to 9.65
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.24 | 2 | 25.9 | 2.27 | 9.35 | 5.44 | 1.03 | 3.456321 |
| 2 | 15.13 | not given | not given | 7.84 | 3.78 | 3.28 | 3.19 | 3.456071 |
| 3 | 23.47 | 2.8 | 9.65 | 10.62 | 0.99 | 1.01 | 5.46 | 3.461385 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.584 | 1.2 | 1.834 / 37.2 | element 1 |
| 2 | 19.564 | 6 | 1.51633 / 64.1 | element 2 |
| 3 | -71.69 | 0.15 | air |  |
| 4 | 38.124 | 2.8 | 1.7725 / 49.6 | element 3 |
| 5 | -100.187 | d5 | air |  |
| 6 | 97.637 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 14.118 | 2 | air |  |
| 8 | -11.793 | 0.8 | 1.834 / 37.2 | element 5 |
| 9 | 7.468 | 2.5 | 1.84666 / 23.9 | element 6 |
| 10 | -57.161 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 35.066 | 2 | 1.7725 / 49.6 | element 7 |
| 13 | -25.503 | 0.15 | air |  |
| 14 | 7.235 | 3 | 1.60311 / 60.7 | element 8 |
| 15 | -57.755 | 0.5 | air |  |
| 16 | -24.601 | 3.5 | 1.84666 / 23.9 | element 9 |
| 17 | 5.936 | 2.24 | air |  |
| 18 | 13.783 | 2 | 1.834 / 37.2 | element 10 |
| 19 | -20.396 | d19 | air |  |
| 20 | infinity | 6.45 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.24 | mm | 0.033 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.46 | mm | 0.0138 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 15.13 | mm | 0.0605 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.46 | mm | 0.0138 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 23.47 | mm | 0.0939 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.46 | mm | 0.0138 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
