# Fisheye lens, 10 elements, 2.85 mm, f/1.8

- lens: US7173776B2/embodiment-3
- source: US7173776B2
- example: Embodiment 3, in text.md
- type: fisheye lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 1.8
- half_field_deg: 89
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by PENTAX Corporation from the patent "Fisheye lens system". It has 10 elements with
spherical surfaces only. The focal length is 2.85 mm at f/1.8, with a half field of 89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.059 behind surface 11, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.31 | 1.8 | 1.51633 / 64.1 | element 1 |
| 2 | 15.526 | 4.02 | air |  |
| 3 | 22.415 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 10.053 | 3.61 | air |  |
| 5 | 19.896 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 7.774 | 3.5 | air |  |
| 7 | 144.158 | 6.19 | 1.69895 / 30.1 | element 4 |
| 8 | -8.933 | 1.01 | 1.72916 / 54.7 | element 5 |
| 9 | 9.121 | 0.89 | air |  |
| 10 | 21.24 | 5.66 | 1.7552 / 27.5 | element 6 |
| 11 | -21.24 | 7.66 | air |  |
| 12 | -195.23 | 2.44 | 1.84666 / 23.8 | element 7 |
| 13 | 10.609 | 3.98 | 1.72916 / 54.7 | element 8 |
| 14 | -17.468 | 0.1 | air |  |
| 15 | 27.07 | 3.35 | 1.48749 / 70.2 | element 9 |
| 16 | -27.07 | 0.14 | air |  |
| 17 | 13.117 | 3.68 | 1.48749 / 70.2 | element 10 |
| 18 | -962.47 | 8.95 | air |  |
| 19 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 20 | infinity | -0.0022 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10.11 | mm | 0.0404 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
