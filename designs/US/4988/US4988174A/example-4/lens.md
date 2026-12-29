# Zoom lens, 14 elements, 1 to 7.6 mm, f/1.2 to 1.8

- lens: US4988174A/example-4
- source: US4988174A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.2 to 1.8
- half_field_deg: 25.4 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 7.6 mm at f/1.2 to 1.8, with a half field of 25.4 to 3.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.2 | 25.4 | 0.16 | 3.25 | 0.37 | 0.525991 |
| 2 | 2.7 | not given | not given | 2.1 | 0.78 | 0.9 | 0.524396 |
| 3 | 7.6 | 1.8 | 3.55 | 3.21 | 0.45 | 0.12 | 0.533292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.103 | 0.212 | 1.80518 / 25.4 | element 1 |
| 2 | 4.87 | 0.793 | 1.60311 / 60.7 | element 2 |
| 3 | -11.995 | 0.022 | air |  |
| 4 | 3.965 | 0.446 | 1.6968 / 55.5 | element 3 |
| 5 | 10.485 | d5 | air |  |
| 6 | 20.817 | 0.111 | 1.7725 / 49.6 | element 4 |
| 7 | 1.637 | 0.435 | air |  |
| 8 | -2.01 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 2.01 | 0.29 | 1.84666 / 23.9 | element 6 |
| 10 | -61.036 | d10 | air |  |
| 11 | -3.438 | 0.122 | 1.6968 / 55.5 | element 7 |
| 12 | -30.938 | d12 | air |  |
| 13 | 14.76 | 0.513 | 1.60311 / 60.7 | element 8 |
| 14 | -2.751 | 0.11 | air |  |
| 15 | infinity | 0.277 | air | stop |
| 16 | 3.449 | 0.625 | 1.63854 / 55.4 | element 9 |
| 17 | -5.593 | 0.177 | air |  |
| 18 | -2.699 | 0.145 | 1.80518 / 25.4 | element 10 |
| 19 | 29.093 | 0.016 | air |  |
| 20 | 2.353 | 0.614 | 1.65844 / 50.9 | element 11 |
| 21 | -14.644 | 1.139 | air |  |
| 22 | -64.707 | 0.089 | 1.834 / 37.2 | element 12 |
| 23 | 1.453 | 0.162 | air |  |
| 24 | 7.167 | 0.312 | 1.51633 / 64.1 | element 13 |
| 25 | -2.4 | 0.016 | air |  |
| 26 | 1.583 | 0.402 | 1.62299 / 58.2 | element 14 |
| 27 | 206.428 | 0.558 | air |  |
| 28 | infinity | 0.446 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 2.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
