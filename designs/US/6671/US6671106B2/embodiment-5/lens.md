# Telephoto lens, 4 elements, 10 mm, f/4

- lens: US6671106B2/embodiment-5
- source: US6671106B2
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 4
- half_field_deg: 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Pentax Corporation from the patent "Telescopic lens system". It has 4 elements
with spherical surfaces only. The focal length is 10 mm at f/4, with a half field of 3.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.935 | 0.595 | 1.497 / 81.6 | element 1 |
| 2 | -3.592 | 0.298 | 1.51742 / 52.4 | element 2 |
| 3 | 22.78 | 2.808 | air |  |
| 4 | 2.831 | 0.34 | 1.51633 / 64.1 | element 3 |
| 5 | 4.547 | 0.425 | air |  |
| 6 | 2.021 | 0.319 | 1.62004 / 36.3 | element 4 |
| 7 | 1.576 | 4.026 | air |  |
| 8 | infinity | 0.531 | 1.51633 / 64.1 |  |
| 9 | infinity | 1.063 | air |  |
| 10 | infinity | 0.213 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.105781 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.11 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
