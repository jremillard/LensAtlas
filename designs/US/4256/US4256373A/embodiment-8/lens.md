# Fisheye lens, 9 elements, 1 mm, f/2.8

- lens: US4256373A/embodiment-8
- source: US4256373A
- example: Embodiment 8, in text.md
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
- Stop: 0.0981 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.49 | 0.1308 | 1.713 / 53.93 | element 1 |
| 2 | 0.9129 | 0.5754 | air |  |
| 3 | 2.9563 | 0.0981 | 1.62041 / 60.29 | element 2 |
| 4 | 0.7641 | 0.3269 | air |  |
| 5 | 1.437 | 0.425 | 1.59551 / 39.44 | element 3 |
| 6 | -0.891 | 0.0981 | 1.61762 / 52.65 | element 4 |
| 7 | -5.7603 | 0.0066 | air |  |
| 8 | 2.8357 | 0.1569 | 1.59551 / 39.44 | element 5 |
| 9 | -3.1139 | 0.0129 | air |  |
| 10 | -3.2992 | 0.0523 | 1.7106 / 43.25 | element 6 |
| 11 | 3.2996 | 0.1274 | air |  |
| 12 | infinity | 0.0916 | 1.5186 / 60.1 |  |
| 13 | infinity | 0.1962 | air |  |
| 14 | -6.0974 | 0.3641 | 1.497 / 81.6 | element 7 |
| 15 | -1.0247 | 0.0066 | air |  |
| 16 | 3.1347 | 0.2943 | 1.48749 / 70.15 | element 8 |
| 17 | -0.8274 | 0.0916 | 1.80518 / 25.43 | element 9 |
| 18 | -1.7774 | 2.368312 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.369 | mm | 0.00948 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
