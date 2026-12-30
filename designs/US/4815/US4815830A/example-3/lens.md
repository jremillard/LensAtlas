# Zoom lens, 4 elements, 40 to 60 mm, f/5.6 to 8

- lens: US4815830A/example-3
- source: US4815830A
- example: Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 5.6 to 8
- half_field_deg: 28.4 to 19.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small sized zoom lens". It has 4 elements
with spherical surfaces only. The focal length is 40 to 60 mm at f/5.6 to 8, with a half field of
28.4 to 19.85 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 40 | 5.6 | 28.4 | 32.73 | 2.240074 |
| 2 | 60 | 8 | 19.85 | 5.96 | 46.70893 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.24 | 2.53 | 1.81 / 35.3 | element 1 |
| 2 | -1846.17 | 2.62 | air |  |
| 3 | -23.61 | 1 | 1.80518 / 25.4 | element 2 |
| 4 | 34.29 | 3.34 | air |  |
| 5 | -2302.9 | 3.3 | 1.83481 / 42.7 | element 3 |
| 6 | -18.53 | d6 | air |  |
| 7 | -22.08 | 1.68 | 1.51633 / 64.1 | element 4 |
| 8 | -45.84 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
