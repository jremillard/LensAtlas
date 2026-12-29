# Fisheye lens, 8 elements, 1 mm, f/2.8

- lens: US4256373A/embodiment-2
- source: US4256373A
- example: Embodiment 2, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Minolta Camera Kabushiki Kaisha from the patent "Fish eye lens system". It has 8
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 90
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.09605 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.9312 | 0.1281 | 1.713 / 53.93 | element 1 |
| 2 | 0.7342 | 0.57 | air |  |
| 3 | 1.1931 | 0.0961 | 1.618 / 63.38 | element 2 |
| 4 | 0.7488 | 0.3202 | air |  |
| 5 | 1.7392 | 0.4163 | 1.60342 / 38.01 | element 3 |
| 6 | -0.8257 | 0.0961 | 1.61762 / 52.65 | element 4 |
| 7 | -17.467 | 0.0961 | air |  |
| 8 | infinity | 0.0897 | 1.5186 / 60.1 |  |
| 9 | infinity | 0.1921 | air |  |
| 10 | -2.3002 | 0.1665 | 1.48749 / 70.15 | element 5 |
| 11 | -1.1058 | 0.0064 | air |  |
| 12 | -43.146 | 0.064 | 1.80518 / 25.43 | element 6 |
| 13 | 1.6206 | 0.1921 | 1.5168 / 64.12 | element 7 |
| 14 | -1.7648 | 0.0064 | air |  |
| 15 | 2.9724 | 0.2562 | 1.48749 / 70.15 | element 8 |
| 16 | -3.3007 | 2.418556 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.418 | mm | 0.00967 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
