# Fisheye lens, 9 elements, 1 mm, f/2.8

- lens: US4412726A/embodiment-3
- source: US4412726A
- example: Embodiment 3, in text.md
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
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1421 | 0.1299 | 1.713 / 53.93 | element 1 |
| 2 | 0.7439 | 0.5688 | air |  |
| 3 | 1.4389 | 0.0938 | 1.618 / 63.38 | element 2 |
| 4 | 0.7998 | 0.3313 | air |  |
| 5 | 7.0679 | 0.125 | 1.805 / 40.97 | element 3 |
| 6 | infinity | 0.0063 | air |  |
| 7 | 1.5149 | 0.3588 | 1.59551 / 39.23 | element 4 |
| 8 | -0.7304 | 0.0969 | 1.6228 / 56.98 | element 5 |
| 9 | 4.403 | 0.0806 | air |  |
| 10 | infinity | 0.0938 | 1.581 / 41 |  |
| 11 | infinity | 0.1875 | air |  |
| 12 | -3.5894 | 0.05 | 1.58144 / 40.83 | element 6 |
| 13 | 1.2959 | 0.25 | 1.63854 / 55.62 | element 7 |
| 14 | -1.0011 | 0.0063 | air |  |
| 15 | 3.1647 | 0.2919 | 1.48749 / 70.15 | element 8 |
| 16 | -0.7778 | 0.0913 | 1.80518 / 25.43 | element 9 |
| 17 | -1.9458 | 2.21286 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.213 | mm | 0.00885 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
