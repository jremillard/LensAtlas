# Projection lens, 8 elements, 100 mm, f/7

- lens: US4913540A/example-2
- source: US4913540A
- example: Example 2, in text.md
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

- Object at a distance of 1752.447 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.831 | 2.5 | 1.69895 / 30.1 | element 1 |
| 2 | -230.303 | 21.02 | air |  |
| 3 | -709.149 | 5.07 | 1.80518 / 25.4 | element 2 |
| 4 | -50.002 | 1.87 | 1.7495 / 35.3 | element 3 |
| 5 | 106.436 | 10.45 | air |  |
| 6 | -26.971 | 3.75 | 1.80518 / 25.4 | element 4 |
| 7 | -348.129 | 20.35 | 1.56873 / 63.1 | element 5 |
| 8 | -41.819 | 0.62 | air |  |
| 9 | -141.815 | 13.19 | 1.56873 / 63.1 | element 6 |
| 10 | -68.19 | 0.62 | air |  |
| 11 | -927.409 | 17.21 | 1.51633 / 64.1 | element 7 |
| 12 | -98.818 | 0.62 | air |  |
| 13 | 414.839 | 16.98 | 1.51633 / 64.1 | element 8 |
| 14 | -175.857 | 121.64 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.057 but no object distance. The object distance and the
  last thickness are calculated from it.
