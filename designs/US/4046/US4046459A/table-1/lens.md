# Camera lens, 7 elements, 1 mm, f/2.8

- lens: US4046459A/table-1
- source: US4046459A
- example: Table 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus wide angle objective lens
system". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1726 | 0.0632 | 1.61117 / 55.9 | element 1 |
| 2 | 0.5675 | 0.229 | air |  |
| 3 | 1.9078 | 0.0526 | 1.56965 / 49.4 | element 2 |
| 4 | 0.684 | 0.1909 | air |  |
| 5 | 1.8065 | 0.1053 | 1.7495 / 35.2 | element 3 |
| 6 | 13.2025 | 0.151 | air |  |
| 7 | 1.1998 | 0.4009 | 1.713 / 53.9 | element 4 |
| 8 | -1.3263 | 0.2315 | air |  |
| 9 | -0.7066 | 0.0351 | 1.76182 / 26.6 | element 5 |
| 10 | 1.7226 | 0.0386 | air |  |
| 11 | -3.0411 | 0.1088 | 1.7725 / 49.7 | element 6 |
| 12 | -0.6435 | 0.007 | air |  |
| 13 | -4.612 | 0.0912 | 1.7725 / 49.7 | element 7 |
| 14 | -1.2212 | 1.280775 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.2807 | mm | 0.006 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
