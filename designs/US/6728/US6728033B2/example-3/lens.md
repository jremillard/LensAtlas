# Telephoto lens, 12 elements, 134.4 mm, f/2.9

- lens: US6728033B2/example-3
- source: US6728033B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.4
- f_number: 2.9
- half_field_deg: 9.14
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Image stabilizing optical lens device
with decentering of lens sub-unit". It has 12 elements with spherical surfaces only. The focal
length is 134.4 mm at f/2.9, with a half field of 9.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.145 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.37 | 7.5 | 1.51633 / 64.2 | element 1 |
| 2 | -222.89 | 0.2 | air |  |
| 3 | 61.87 | 6 | 1.51633 / 64.2 | element 2 |
| 4 | 909.3 | 1.5 | air |  |
| 5 | -315.45 | 2 | 1.80518 / 25.4 | element 3 |
| 6 | 91.94 | 0.2 | air |  |
| 7 | 61.86 | 4.5 | 1.51633 / 64.2 | element 4 |
| 8 | 354.65 | 20 | air |  |
| 9 | 236.29 | 3 | 1.80518 / 25.4 | element 5 |
| 10 | -72.5 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 43 | 13 | air |  |
| 12 | 235.58 | 3.5 | 1.76182 / 26.5 | element 7 |
| 13 | -36.42 | 1.3 | 1.51742 / 52.4 | element 8 |
| 14 | 68.66 | 1.5 | air |  |
| 15 | -91.17 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | 46.32 | 3 | air |  |
| 17 | 124.54 | 3 | 1.7725 / 49.6 | element 10 |
| 18 | -105.77 | 0.2 | air |  |
| 19 | 53.64 | 5.5 | 1.7725 / 49.6 | element 11 |
| 20 | -33.65 | 1.3 | 1.80518 / 25.4 | element 12 |
| 21 | 500.8 | 50.296705 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.4 | mm | 0.538 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 50.299 | mm | 0.201 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
