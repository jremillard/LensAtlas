# Zoom lens, 14 elements, 1 to 5.95 mm, f/1.4

- lens: US4653874A/example-1
- source: US4653874A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.95
- f_number: 1.4
- half_field_deg: 25.55 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.95 mm at f/1.4, with a half field of 25.55 to 4.6 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25.55 | 0.145 | 2.877 | 0.296 | 0.066717 |
| 2 | 2.85 | 1.4 | not given | 2.013 | 0.74 | 0.564 | 0.068599 |
| 3 | 5.95 | 1.4 | 4.6 | 2.812 | 0.256 | 0.249 | 0.071926 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.818 | 0.74 | 1.6968 / 55.5 | element 1 |
| 2 | -10.748 | 0.13 | air |  |
| 3 | -9.585 | 0.26 | 1.84666 / 23.9 | element 2 |
| 4 | 70.157 | 0.01 | air |  |
| 5 | 4.587 | 0.52 | 1.60311 / 60.7 | element 3 |
| 6 | 30.982 | d6 | air |  |
| 7 | 5.469 | 0.1 | 1.7725 / 49.6 | element 4 |
| 8 | 1.455 | 0.43 | air |  |
| 9 | -1.686 | 0.09 | 1.6968 / 55.5 | element 5 |
| 10 | 2.542 | 0.27 | 1.84666 / 23.9 | element 6 |
| 11 | -23.551 | d11 | air |  |
| 12 | -2.373 | 0.09 | 1.6968 / 55.5 | element 7 |
| 13 | -33.501 | d13 | air |  |
| 14 | infinity | 0.09 | air | stop |
| 15 | 9.23 | 0.44 | 1.63854 / 55.4 | element 8 |
| 16 | -1.961 | 0.09 | air |  |
| 17 | 2.774 | 0.35 | 1.60311 / 60.7 | element 9 |
| 18 | -7.043 | 0.18 | air |  |
| 19 | -2.216 | 0.11 | 1.7552 / 27.5 | element 10 |
| 20 | 16.712 | 0.01 | air |  |
| 21 | 1.872 | 0.43 | 1.60311 / 60.7 | element 11 |
| 22 | -46.772 | 1.47 | air |  |
| 23 | -29.353 | 0.13 | 1.51633 / 64.1 | element 12 |
| 24 | -3.739 | 0.01 | air |  |
| 25 | 1.791 | 0.24 | 1.60311 / 60.7 | element 13 |
| 26 | 14.077 | 0.17 | air |  |
| 27 | -1.175 | 0.09 | 1.80518 / 25.4 | element 14 |
| 28 | -2.544 | 0.17 | air |  |
| 29 | infinity | 0.52 | 1.51633 / 64.1 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.85 | mm | 0.0114 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 5.95 | mm | 0.0238 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
