# Zoom lens, 14 elements, 1 to 5.6 mm, f/1.2 to 1.75

- lens: US4770510A/example-5
- source: US4770510A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.6
- f_number: 1.2 to 1.75
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.6 mm at f/1.2 to 1.75, with a half field of 23.3 degrees.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.2 | 23.3 | 0.136 | 2.0697 | 0.3129 | 0.612055 |
| 2 | 5.6 | 1.75 | not given | 2.076 | 0.3216 | 0.12082 | 0.612225 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.045 | 0.129 | 1.80518 / 25.4 | element 1 |
| 2 | 3.319 | 0.688 | 1.51633 / 64.1 | element 2 |
| 3 | -12.773 | 0.016 | air |  |
| 4 | 2.849 | 0.494 | 1.60311 / 60.7 | element 3 |
| 5 | 14.786 | d5 | air |  |
| 6 | 7.577 | 0.086 | 1.6968 / 55.5 | element 4 |
| 7 | 1.232 | 0.371 | air |  |
| 8 | -1.575 | 0.086 | 1.6968 / 55.5 | element 5 |
| 9 | 1.615 | 0.322 | 1.84666 / 23.9 | element 6 |
| 10 | 21.237 | d10 | air |  |
| 11 | -3.22 | 0.086 | 1.6968 / 55.5 | element 7 |
| 12 | 67.339 | d12 | air |  |
| 13 | 25.881 | 0.483 | 1.713 / 53.8 | element 8 |
| 14 | -2.178 | 0.107 | air |  |
| 15 | infinity | 0.215 | air | stop |
| 16 | 3.765 | 0.376 | 1.63854 / 55.4 | element 9 |
| 17 | -7.882 | 0.178 | air |  |
| 18 | -2.445 | 0.107 | 1.80518 / 25.4 | element 10 |
| 19 | -11.361 | 0.016 | air |  |
| 20 | 2.979 | 0.301 | 1.65844 / 50.9 | element 11 |
| 21 | 35.597 | 1.397 | air |  |
| 22 | 4.981 | 0.086 | 1.80518 / 25.4 | element 12 |
| 23 | 1.803 | 0.132 | air |  |
| 24 | 5.727 | 0.333 | 1.51633 / 64.1 | element 13 |
| 25 | -2.322 | 0.016 | air |  |
| 26 | 2.098 | 0.311 | 1.51633 / 64.1 | element 14 |
| 27 | -12.73 | 0.43 | air |  |
| 28 | infinity | 0.591 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 5.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
