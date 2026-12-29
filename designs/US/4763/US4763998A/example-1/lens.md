# Zoom lens, 14 elements, 1 to 5.52 mm, f/1.25 to 1.75

- lens: US4763998A/example-1
- source: US4763998A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.52
- f_number: 1.25 to 1.75
- half_field_deg: 28.5 to 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 1 to 5.52 mm at f/1.25 to 1.75, with a half field of
28.5 to 5.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 28.5 | 0.153 | 2.1992 | 1.6231 | 0.4302 | 0.590197 |
| 2 | 3.1 | not given | not given | 1.588 | 0.7642 | 0.8344 | 1.2189 | 0.590227 |
| 3 | 5.52 | 1.75 | 5.5 | 2.04 | 0.3126 | 0.2552 | 1.7981 | 0.589805 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3271 | 0.2153 | 1.80518 / 25.4 | element 1 |
| 2 | 4.1903 | 0.8419 | 1.60311 / 60.7 | element 2 |
| 3 | -8.2045 | 0.0144 | air |  |
| 4 | 2.9687 | 0.3636 | 1.62299 / 58.2 | element 3 |
| 5 | 6.3151 | d5 | air |  |
| 6 | 19.4638 | 0.1052 | 1.6968 / 55.5 | element 4 |
| 7 | 1.749 | 0.4114 | air |  |
| 8 | -2.1231 | 0.0957 | 1.6968 / 55.5 | element 5 |
| 9 | 2.1236 | 0.3061 | 1.84666 / 23.9 | element 6 |
| 10 | 17.1111 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 111.1357 | 0.3157 | 1.7495 / 35.3 | element 7 |
| 13 | -3.3613 | 0.0144 | air |  |
| 14 | 3.6305 | 0.5932 | 1.62299 / 58.2 | element 8 |
| 15 | -2.3417 | 0.1129 | 1.84666 / 23.9 | element 9 |
| 16 | -5.7841 | d16 | air |  |
| 17 | -2.0491 | 0.1148 | 1.5927 / 35.3 | element 10 |
| 18 | -24.8116 | 0.7845 | air |  |
| 19 | -56.285 | 0.4401 | 1.72 / 50.2 | element 11 |
| 20 | -2.6179 | 0.0144 | air |  |
| 21 | 5.644 | 0.1244 | 1.84666 / 23.9 | element 12 |
| 22 | 1.9298 | 0.2822 | air |  |
| 23 | 7.6877 | 0.3683 | 1.64 / 60.1 | element 13 |
| 24 | -3.9225 | 0.0144 | air |  |
| 25 | 2.3208 | 0.3779 | 1.60311 / 60.7 | element 14 |
| 26 | 19.0217 | 0.4784 | air |  |
| 27 | infinity | 0.4724 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 3.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 5.52 | mm | 0.0221 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
