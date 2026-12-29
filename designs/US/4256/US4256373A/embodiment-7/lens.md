# Fisheye lens, 8 elements, 1 mm, f/2.8

- lens: US4256373A/embodiment-7
- source: US4256373A
- example: Embodiment 7, in text.md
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
- Stop: 0.09265 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1794 | 0.1308 | 1.713 / 53.93 | element 1 |
| 2 | 0.6823 | 0.5753 | air |  |
| 3 | 3.428 | 0.0981 | 1.62041 / 60.29 | element 2 |
| 4 | 0.784 | 0.2162 | air |  |
| 5 | 0.9605 | 0.346 | 1.66892 / 45.01 | element 3 |
| 6 | -2.6786 | 0.0432 | air |  |
| 7 | -1.5868 | 0.0618 | 1.6935 / 51.83 | element 4 |
| 8 | 0.7823 | 0.2471 | 1.66755 / 41.98 | element 5 |
| 9 | -3.4689 | 0.0309 | air |  |
| 10 | infinity | 0.0927 | 1.5186 / 60.1 |  |
| 11 | infinity | 0.1853 | air |  |
| 12 | -52.857 | 0.2101 | 1.497 / 81.6 | element 6 |
| 13 | -1.138 | 0.0062 | air |  |
| 14 | 6.6122 | 0.3089 | 1.48749 / 70.15 | element 7 |
| 15 | -0.635 | 0.0618 | 1.80518 / 25.43 | element 8 |
| 16 | -1.2749 | 2.240512 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.241 | mm | 0.00896 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
