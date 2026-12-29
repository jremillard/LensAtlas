# Fisheye lens, 9 elements, 1 mm, f/2.8

- lens: US4256373A/embodiment-5
- source: US4256373A
- example: Embodiment 5, in text.md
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
- Stop: 0.0979 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.4137 | 0.1305 | 1.713 / 53.93 | element 1 |
| 2 | 0.8952 | 0.5754 | air |  |
| 3 | 2.7567 | 0.0979 | 1.62041 / 60.29 | element 2 |
| 4 | 0.7612 | 0.3269 | air |  |
| 5 | 1.4529 | 0.4248 | 1.59551 / 39.44 | element 3 |
| 6 | -0.9234 | 0.0979 | 1.61762 / 52.65 | element 4 |
| 7 | -4.4441 | 0.0063 | air |  |
| 8 | 2.8495 | 0.1632 | 1.59551 / 39.44 | element 5 |
| 9 | -3.4232 | 0.0653 | 1.744 / 44.9 | element 6 |
| 10 | 3.3546 | 0.1305 | air |  |
| 11 | infinity | 0.0916 | 1.5186 / 60.1 |  |
| 12 | infinity | 0.1958 | air |  |
| 13 | -5.6068 | 0.3269 | 1.497 / 81.6 | element 7 |
| 14 | -1.0073 | 0.0063 | air |  |
| 15 | 3.2416 | 0.2943 | 1.48749 / 70.15 | element 8 |
| 16 | -0.8347 | 0.0916 | 1.84666 / 23.88 | element 9 |
| 17 | -1.6847 | 2.365157 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.365 | mm | 0.00946 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
