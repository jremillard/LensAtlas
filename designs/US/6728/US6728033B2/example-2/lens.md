# Telephoto lens, 11 elements, 134.33 mm, f/2.9

- lens: US6728033B2/example-2
- source: US6728033B2
- example: Example 2, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.33
- f_number: 2.9
- half_field_deg: 9.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Image stabilizing optical lens device
with decentering of lens sub-unit". It has 11 elements with spherical surfaces only. The focal
length is 134.33 mm at f/2.9, with a half field of 9.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.34 | 7 | 1.51633 / 64.2 | element 1 |
| 2 | -2378.61 | 0.2 | air |  |
| 3 | 61.33 | 6 | 1.51633 / 64.2 | element 2 |
| 4 | 345.87 | 0.2 | air |  |
| 5 | 62.48 | 7 | 1.51633 / 64.2 | element 3 |
| 6 | -381.13 | 2 | 1.80518 / 25.4 | element 4 |
| 7 | 78.31 | 20 | air |  |
| 8 | 358.77 | 3 | 1.80518 / 25.4 | element 5 |
| 9 | -55.17 | 1.3 | 1.7725 / 49.6 | element 6 |
| 10 | 43.22 | 13 | air |  |
| 11 | -72.44 | 2.5 | 1.76182 / 26.5 | element 7 |
| 12 | -41.42 | 2 | air |  |
| 13 | -55.26 | 1.2 | 1.7725 / 49.6 | element 8 |
| 14 | 47.27 | 5 | air |  |
| 15 | 104.24 | 3 | 1.7725 / 49.6 | element 9 |
| 16 | -115.9 | 0.2 | air |  |
| 17 | 59.56 | 5 | 1.7725 / 49.6 | element 10 |
| 18 | -61.25 | 1.4 | 1.80518 / 25.4 | element 11 |
| 19 | 817.71 | 50.139868 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.33 | mm | 0.537 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 50.153 | mm | 0.201 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
