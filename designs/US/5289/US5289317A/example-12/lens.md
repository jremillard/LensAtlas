# Zoom lens, 11 elements, 36.2 to 101.85 mm, f/2.9 to 6.8

- lens: US5289317A/example-12
- source: US5289317A
- example: Example 12, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.85
- f_number: 2.9 to 6.8
- half_field_deg: 30.85 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 36.2 to 101.85 mm at f/2.9 to 6.8, with a half field of
30.85 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.9 | 30.85 | 18.75 | 7.81 | 11.416528 |
| 2 | 62.42 | not given | not given | 8.67 | 2.25 | 33.21672 |
| 3 | 101.85 | 6.8 | 12 | 0.3 | 0.35 | 59.484036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.16 | 1.7 | 1.6968 / 55.5 | element 1 |
| 2 | 24.97 | 2.98 | air |  |
| 3 | 29.68 | 3.55 | 1.68893 / 31.1 | element 2 |
| 4 | 138.53 | d4 | air |  |
| 5 | 44.5 | 3.03 | 1.51633 / 64.1 | element 3 |
| 6 | -58.21 | 0.2 | air |  |
| 7 | 25.72 | 2.76 | 1.57135 / 53 | element 4 |
| 8 | 56.85 | 1 | air |  |
| 9 | 58.72 | 3.96 | 1.58144 / 40.8 | element 5 |
| 10 | -22.55 | 1.3 | 1.84666 / 23.9 | element 6 |
| 11 | 89.41 | 1.74 | air |  |
| 12 | infinity | 4.23 | air | stop |
| 13 | 32.19 | 1.2 | 1.834 / 37.2 | element 7 |
| 14 | 21.45 | 1.29 | air |  |
| 15 | 46.5 | 3.16 | 1.62004 / 36.3 | element 8 |
| 16 | -36.12 | d16 | air |  |
| 17 | 410.84 | 3.22 | 1.64769 / 33.8 | element 9 |
| 18 | -28.01 | 3.21 | air |  |
| 19 | -21.7 | 1.2 | 1.744 / 44.8 | element 10 |
| 20 | 67.74 | 4.28 | air |  |
| 21 | -17.96 | 1.5 | 1.62299 / 58.1 | element 11 |
| 22 | -27.36 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 62.42 | mm | 0.25 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 101.85 | mm | 0.407 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
