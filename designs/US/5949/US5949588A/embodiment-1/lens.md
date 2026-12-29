# Wide-angle lens, 3 elements, 100 mm, f/8.25

- lens: US5949588A/embodiment-1
- source: US5949588A
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8.25
- half_field_deg: 79.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide angle lens". It has 3 elements with
spherical surfaces only. The focal length is 100 mm at f/8.25, with a half field of 79.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10.0017 | 1.62041 / 60.14 | element 1 |
| 2 | 101.0675 | 250.0434 | air |  |
| 3 | 89.2665 | 50.0087 | 1.86074 / 23.01 | element 2 |
| 4 | 53.0192 | 20.0035 | 1.5186 / 69.98 | element 3 |
| 5 | -209.9565 | 197.553775 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 197.553 | mm | 0.79 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
