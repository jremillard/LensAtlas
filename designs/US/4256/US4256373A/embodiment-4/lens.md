# Fisheye lens, 9 elements, 1 mm, f/2.8

- lens: US4256373A/embodiment-4
- source: US4256373A
- example: Embodiment 4, in text.md
- type: fisheye lens
- elements: 9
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

A fisheye lens by Minolta Camera Kabushiki Kaisha from the patent "Fish eye lens system". It has 9
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 90
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.09805 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.4152 | 0.1308 | 1.713 / 53.93 | element 1 |
| 2 | 0.7993 | 0.5754 | air |  |
| 3 | 2.3789 | 0.0981 | 1.618 / 63.38 | element 2 |
| 4 | 0.7901 | 0.3269 | air |  |
| 5 | 1.2916 | 0.425 | 1.59551 / 39.44 | element 3 |
| 6 | -0.746 | 0.0981 | 1.618 / 63.38 | element 4 |
| 7 | -7.6734 | 0.1961 | air |  |
| 8 | infinity | 0.0915 | 1.5186 / 60.1 |  |
| 9 | infinity | 0.1961 | air |  |
| 10 | -3.5297 | 0.0654 | 1.71736 / 29.42 | element 5 |
| 11 | 1.1708 | 0.1308 | 1.62041 / 60.29 | element 6 |
| 12 | -1.7175 | 0.0065 | air |  |
| 13 | -23.998 | 0.1635 | 1.62041 / 60.29 | element 7 |
| 14 | -1.7042 | 0.0065 | air |  |
| 15 | 28.172 | 0.2615 | 1.48749 / 70.15 | element 8 |
| 16 | -0.9918 | 0.0654 | 1.80518 / 25.43 | element 9 |
| 17 | -1.6757 | 2.376285 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.376 | mm | 0.0095 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
