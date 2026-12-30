# Fisheye lens, 10 elements, 2.8 mm, f/1.8

- lens: US7173776B2/embodiment-4
- source: US7173776B2
- example: Embodiment 4, in text.md
- type: fisheye lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 1.8
- half_field_deg: 89
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by PENTAX Corporation from the patent "Fisheye lens system". It has 10 elements with
spherical surfaces only. The focal length is 2.8 mm at f/1.8, with a half field of 89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.081 behind surface 11, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.807 | 1.8 | 1.51633 / 64.1 | element 1 |
| 2 | 14.967 | 4.06 | air |  |
| 3 | 21.174 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 9.752 | 3.63 | air |  |
| 5 | 19.668 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 7.861 | 3.58 | air |  |
| 7 | -8095.035 | 6.16 | 1.69895 / 30.1 | element 4 |
| 8 | -9.157 | 1 | 1.72916 / 54.7 | element 5 |
| 9 | 9.229 | 0.96 | air |  |
| 10 | 24.214 | 5.63 | 1.7552 / 27.5 | element 6 |
| 11 | -17.585 | 7.72 | air |  |
| 12 | -211.945 | 2.44 | 1.84666 / 23.8 | element 7 |
| 13 | 10.159 | 4.07 | 1.72916 / 54.7 | element 8 |
| 14 | -16.837 | 0.1 | air |  |
| 15 | 29.479 | 3.35 | 1.48749 / 70.2 | element 9 |
| 16 | -29.18 | 0.13 | air |  |
| 17 | 14.436 | 3.68 | 1.48749 / 70.2 | element 10 |
| 18 | -106.24 | 8.85 | air |  |
| 19 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 20 | infinity | -0.006382 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
