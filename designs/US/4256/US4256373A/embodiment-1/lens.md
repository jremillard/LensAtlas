# Fisheye lens, 8 elements, 1 mm, f/2.8

- lens: US4256373A/embodiment-1
- source: US4256373A
- example: Embodiment 1, in text.md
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
- Stop: 0.0979 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.7033 | 0.1305 | 1.713 / 53.93 | element 1 |
| 2 | 0.8146 | 0.5754 | air |  |
| 3 | 2.3433 | 0.0979 | 1.62041 / 60.29 | element 2 |
| 4 | 0.7204 | 0.3269 | air |  |
| 5 | 1.4258 | 0.251 | 1.71736 / 29.42 | element 3 |
| 6 | -8.7833 | 0.0063 | air |  |
| 7 | 2.8016 | 0.1632 | 1.59551 / 39.44 | element 4 |
| 8 | -3.3885 | 0.0653 | 1.744 / 44.9 | element 5 |
| 9 | 2.8217 | 0.1305 | air |  |
| 10 | infinity | 0.0916 | 1.5186 / 60.1 |  |
| 11 | infinity | 0.1958 | air |  |
| 12 | -4.4012 | 0.3269 | 1.497 / 81.6 | element 6 |
| 13 | -0.9403 | 0.0063 | air |  |
| 14 | 3.7044 | 0.2943 | 1.48749 / 70.15 | element 7 |
| 15 | -0.7556 | 0.0916 | 1.84666 / 23.88 | element 8 |
| 16 | -1.4548 | 2.324585 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.324 | mm | 0.0093 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
