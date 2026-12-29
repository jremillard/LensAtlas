# Fisheye lens, 7 elements, 1 mm, f/2.8

- lens: US4256373A/embodiment-3
- source: US4256373A
- example: Embodiment 3, in text.md
- type: fisheye lens
- elements: 7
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

A fisheye lens by Minolta Camera Kabushiki Kaisha from the patent "Fish eye lens system". It has 7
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
| 1 | 4.3002 | 0.1308 | 1.713 / 53.93 | element 1 |
| 2 | 0.8749 | 0.5754 | air |  |
| 3 | 2.5251 | 0.0981 | 1.618 / 63.38 | element 2 |
| 4 | 0.7493 | 0.3269 | air |  |
| 5 | 1.5718 | 0.425 | 1.59551 / 39.44 | element 3 |
| 6 | -0.9368 | 0.0981 | 1.618 / 63.38 | element 4 |
| 7 | -5.1408 | 0.2864 | air |  |
| 8 | infinity | 0.0915 | 1.5186 / 60.1 |  |
| 9 | infinity | 0.1961 | air |  |
| 10 | -4.9875 | 0.3269 | 1.497 / 81.6 | element 5 |
| 11 | -0.9931 | 0.0065 | air |  |
| 12 | 3.8522 | 0.2942 | 1.48749 / 70.15 | element 6 |
| 13 | -0.8112 | 0.0915 | 1.80518 / 25.43 | element 7 |
| 14 | -1.7327 | 2.391368 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.391 | mm | 0.00956 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
