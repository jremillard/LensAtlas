# Zoom lens, 13 elements, 8.3 to 45.84 mm, f/1.2 to 1.7

- lens: US4763998A/example-7
- source: US4763998A
- example: Example 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.3 to 45.84
- f_number: 1.2 to 1.7
- half_field_deg: 25.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 8.3 to 45.84 mm at f/1.2 to 1.7, with a half field of
25.75 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.3 | 1.2 | 25.75 | 2.114 | 22.838 | 13.701 | 3.8 | 4.135492 |
| 2 | 45.84 | 1.7 | not given | 20.039 | 4.914 | 1.068 | 16.433 | 4.137835 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.02 | 1.6 | 1.80518 / 25.4 | element 1 |
| 2 | 41.71 | 5.5 | 1.60311 / 60.7 | element 2 |
| 3 | -82.7 | 0.15 | air |  |
| 4 | 26.94 | 2.8 | 1.62299 / 58.2 | element 3 |
| 5 | 52.37 | d5 | air |  |
| 6 | -126 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 16.21 | 2.88 | air |  |
| 8 | -24.86 | 1 | 1.6968 / 55.5 | element 5 |
| 9 | 16.83 | 3.5 | 1.84666 / 23.9 | element 6 |
| 10 | 886.33 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 101.08 | 3.2 | 1.713 / 53.8 | element 7 |
| 13 | -32.81 | 0.15 | air |  |
| 14 | 32.19 | 4.6 | 1.6968 / 55.5 | element 8 |
| 15 | -24.48 | 1 | 1.84666 / 23.9 | element 9 |
| 16 | -280.56 | d16 | air |  |
| 17 | -18.73 | 1 | 1.60311 / 60.7 | element 10 |
| 18 | 339.07 | 7.01 | air |  |
| 19 | 62.92 | 4.3 | 1.6968 / 55.5 | element 11 |
| 20 | -26.84 | 0.15 | air |  |
| 21 | 19.5 | 1 | 1.84666 / 23.9 | element 12 |
| 22 | 11.89 | 1.41 | air |  |
| 23 | 18.74 | 4.3 | 1.713 / 53.8 | element 13 |
| 24 | -91.08 | 5 | air |  |
| 25 | infinity | 5.5 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.3 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 45.84 | mm | 0.183 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
