# Telephoto lens, 4 elements, 10 mm, f/4

- lens: US6671106B2/embodiment-2
- source: US6671106B2
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 4
- half_field_deg: 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Pentax Corporation from the patent "Telescopic lens system". It has 4 elements
with spherical surfaces only. The focal length is 10 mm at f/4, with a half field of 4.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.113 | 0.619 | 1.48749 / 70.2 | element 1 |
| 2 | -4.273 | 0.323 | 1.54814 / 45.8 | element 2 |
| 3 | 71.749 | 2.692 | air |  |
| 4 | 2.645 | 0.404 | 1.51633 / 64.1 | element 3 |
| 5 | 7.516 | 0.133 | air |  |
| 6 | 3.03 | 0.323 | 1.58144 / 40.7 | element 4 |
| 7 | 1.75 | 3.899 | air |  |
| 8 | infinity | 0.673 | 1.51633 / 64.1 |  |
| 9 | infinity | 1.346 | air |  |
| 10 | infinity | 0.269 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.136034 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.14 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
