# Camera lens, 8 elements, 6.5 mm, f/2.8

- lens: US6924947B2/embodiment-1-lens-table-2
- source: US6924947B2
- example: Embodiment 1 lens table 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.5
- f_number: 2.8
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Wide-angle lens system". It has 8 elements with
spherical surfaces only. The focal length is 6.5 mm at f/2.8, with a half field of 32.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.911 | 1 | 1.72 / 42 | element 1 |
| 2 | 9.182 | 2.32 | air |  |
| 3 | 56.186 | 2.27 | 1.7552 / 27.5 | element 2 |
| 4 | -27.821 | 0.2 | air |  |
| 5 | 25.691 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 5.511 | 1.91 | air |  |
| 7 | -117.079 | 1.94 | 1.72825 / 28.5 | element 4 |
| 8 | 59.244 | 3.15 | air |  |
| 9 | 22.134 | 3.5 | 1.80518 / 25.4 | element 5 |
| 10 | -43.955 | 7.07 | air |  |
| 11 | -40.833 | 1 | 1.80518 / 25.4 | element 6 |
| 12 | 9.186 | 2.08 | 1.51742 / 52.4 | element 7 |
| 13 | -10.794 | 0.2 | air |  |
| 14 | 19.777 | 1.77 | 1.6968 / 55.5 | element 8 |
| 15 | -17.082 | 4.31 | air |  |
| 16 | infinity | 9 | 1.51633 / 64.1 |  |
| 17 | infinity | 3 | air |  |
| 18 | infinity | 3.29 | 1.51633 / 64.1 |  |
| 19 | infinity | -0.002695 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.5 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 15.42 | mm | 0.0617 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
