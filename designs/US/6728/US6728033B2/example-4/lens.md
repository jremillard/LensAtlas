# Telephoto lens, 11 elements, 134.45 mm, f/2.9

- lens: US6728033B2/example-4
- source: US6728033B2
- example: Example 4, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.45
- f_number: 2.9
- half_field_deg: 9.14
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Image stabilizing optical lens device
with decentering of lens sub-unit". It has 11 elements with spherical surfaces only. The focal
length is 134.45 mm at f/2.9, with a half field of 9.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.14 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.44 | 7 | 1.60311 / 60.7 | element 1 |
| 2 | -481.91 | 0.2 | air |  |
| 3 | 53.62 | 6.5 | 1.60311 / 60.7 | element 2 |
| 4 | -630.77 | 1.5 | air |  |
| 5 | -274.49 | 2 | 1.80518 / 25.4 | element 3 |
| 6 | 85.53 | 20 | air |  |
| 7 | 80.43 | 3 | 1.60342 / 38 | element 4 |
| 8 | 289.23 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 36.78 | 13 | air |  |
| 10 | 68.99 | 3.5 | 1.76182 / 26.5 | element 6 |
| 11 | -42.67 | 1.3 | 1.60311 / 60.7 | element 7 |
| 12 | 29.1 | 3 | air |  |
| 13 | -53.18 | 1.3 | 1.7725 / 49.6 | element 8 |
| 14 | 220.2 | 3 | air |  |
| 15 | 91.48 | 3.5 | 1.7725 / 49.6 | element 9 |
| 16 | -89.23 | 0.2 | air |  |
| 17 | 57.57 | 6 | 1.60311 / 60.7 | element 10 |
| 18 | -34.49 | 1.5 | 1.80518 / 25.4 | element 11 |
| 19 | -182.92 | 50.342208 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.45 | mm | 0.538 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 50.345 | mm | 0.201 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
