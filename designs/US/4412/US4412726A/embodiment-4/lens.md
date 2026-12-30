# Fisheye lens, 9 elements, 1 mm, f/2.8

- lens: US4412726A/embodiment-4
- source: US4412726A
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
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.4368 | 0.1299 | 1.713 / 53.93 | element 1 |
| 2 | 0.7709 | 0.5688 | air |  |
| 3 | 1.3528 | 0.0938 | 1.618 / 63.38 | element 2 |
| 4 | 0.7734 | 0.3313 | air |  |
| 5 | 1.3673 | 0.3588 | 1.59551 / 39.23 | element 3 |
| 6 | -0.7178 | 0.0625 | 1.6228 / 56.98 | element 4 |
| 7 | 8.6559 | 0.2375 | 1.805 / 40.97 | element 5 |
| 8 | 14.0377 | 0.0806 | air |  |
| 9 | infinity | 0.0938 | 1.581 / 41 |  |
| 10 | infinity | 0.1875 | air |  |
| 11 | -2.838 | 0.05 | 1.59551 / 39.23 | element 6 |
| 12 | 1.9923 | 0.2188 | 1.6516 / 58.6 | element 7 |
| 13 | -1.0701 | 0.0063 | air |  |
| 14 | 3.5704 | 0.2188 | 1.48749 / 70.15 | element 8 |
| 15 | -0.8001 | 0.0625 | 1.80518 / 25.43 | element 9 |
| 16 | -1.6272 | 2.261287 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.261 | mm | 0.00904 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
