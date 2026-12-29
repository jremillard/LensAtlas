# Projection lens, 8 elements, 100 mm, f/7

- lens: US4913540A/example-5
- source: US4913540A
- example: Example 5, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 7
- half_field_deg: 26
- magnification: -0.057
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telecentric projection
lens system". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/7,
with a half field of 26 degrees. It is used at a magnification of -0.057.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1752.835 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.23 | 3.12 | 1.68893 / 31.1 | element 1 |
| 2 | -199.625 | 16.6 | air |  |
| 3 | -174.585 | 4.03 | 1.48749 / 70.2 | element 2 |
| 4 | -72.378 | 2.87 | 1.804 / 46.6 | element 3 |
| 5 | 87.28 | 6 | air |  |
| 6 | -49 | 5.62 | 1.76182 / 26.6 | element 4 |
| 7 | -31.011 | 4.98 | air |  |
| 8 | -25.206 | 4.44 | 1.80518 / 25.4 | element 5 |
| 9 | -272.225 | 19.75 | 1.56873 / 63.1 | element 6 |
| 10 | -40.941 | 1.25 | air |  |
| 11 | -230.941 | 19.29 | 1.51633 / 64.1 | element 7 |
| 12 | -64.03 | 0.62 | air |  |
| 13 | 411.48 | 24.99 | 1.51633 / 64.1 | element 8 |
| 14 | -108.432 | 121.6114 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.057 but no object distance. The object distance and the
  last thickness are calculated from it.
