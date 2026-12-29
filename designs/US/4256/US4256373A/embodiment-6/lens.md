# Fisheye lens, 8 elements, 1 mm, f/2.8

- lens: US4256373A/embodiment-6
- source: US4256373A
- example: Embodiment 6, in text.md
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
- Stop: 0.0772 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.3911 | 0.1236 | 1.713 / 53.93 | element 1 |
| 2 | 0.7271 | 0.5437 | air |  |
| 3 | 1.2077 | 0.0927 | 1.618 / 63.38 | element 2 |
| 4 | 0.773 | 0.3089 | air |  |
| 5 | 1.2695 | 0.4016 | 1.59551 / 39.44 | element 3 |
| 6 | -0.7588 | 0.0927 | 1.618 / 63.38 | element 4 |
| 7 | -6.3137 | 0.0309 | air |  |
| 8 | infinity | 0.0865 | 1.5186 / 60.1 |  |
| 9 | infinity | 0.1544 | air |  |
| 10 | -1.8331 | 0.0618 | 1.80518 / 25.43 | element 5 |
| 11 | 1.4365 | 0.1853 | 1.5168 / 64.12 | element 6 |
| 12 | -1.3977 | 0.0062 | air |  |
| 13 | -14.806 | 0.1359 | 1.62041 / 60.29 | element 7 |
| 14 | -1.5592 | 0.0062 | air |  |
| 15 | 17.99 | 0.1853 | 1.62041 / 60.29 | element 8 |
| 16 | -1.756 | 2.313572 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.314 | mm | 0.00926 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
