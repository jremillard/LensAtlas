# Zoom lens, 10 elements, 36.22 to 130.5 mm, f/3.6 to 8.1

- lens: US5289317A/example-13
- source: US5289317A
- example: Example 13, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 130.5
- f_number: 3.6 to 8.1
- half_field_deg: 30.85 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.22 to 130.5 mm at f/3.6 to 8.1, with a half field of
30.85 to 9.4 degrees. The table gives 3 positions.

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
| 1 | 36.22 | 3.6 | 30.85 | 25.22 | 8.74 | 10.127308 |
| 2 | 73.32 | not given | not given | 11.5 | 1.82 | 38.631366 |
| 3 | 130.5 | 8.1 | 9.4 | 0.89 | 0.42 | 72.350459 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67.29 | 1.75 | 1.744 / 44.8 | element 1 |
| 2 | 25.51 | 1.19 | air |  |
| 3 | 26.35 | 5.19 | 1.58347 / 29.8 | element 2 |
| 4 | -379.76 | d4 | air |  |
| 5 | 58.08 | 2.37 | 1.51633 / 64.1 | element 3 |
| 6 | -127.87 | 0.19 | air |  |
| 7 | 29.44 | 5.89 | 1.57099 / 50.8 | element 4 |
| 8 | -22.67 | 2.24 | 1.84666 / 23.9 | element 5 |
| 9 | -169.15 | 2.11 | air |  |
| 10 | infinity | 6.28 | air | stop |
| 11 | 69.7 | 1.33 | 1.834 / 37.2 | element 6 |
| 12 | 25.11 | 0.6 | air |  |
| 13 | 44.09 | 2.66 | 1.69895 / 30.1 | element 7 |
| 14 | -40.91 | d14 | air |  |
| 15 | 219.21 | 2.8 | 1.62004 / 36.3 | element 8 |
| 16 | -35.98 | 4.8 | air |  |
| 17 | -29.52 | 1.3 | 1.834 / 37.2 | element 9 |
| 18 | 76.46 | 4.64 | air |  |
| 19 | -20.44 | 1.5 | 1.62299 / 58.1 | element 10 |
| 20 | -42.52 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 73.32 | mm | 0.293 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 130.5 | mm | 0.522 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
