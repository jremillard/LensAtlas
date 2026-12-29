# Wide-angle lens, 3 elements, 100 mm, f/8.23

- lens: US5949588A/embodiment-2
- source: US5949588A
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8.23
- half_field_deg: 79.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide angle lens". It has 3 elements with
spherical surfaces only. The focal length is 100 mm at f/8.23, with a half field of 79.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15.0285 | 1.62041 / 60.14 | element 1 |
| 2 | 101.4156 | 250.4754 | air |  |
| 3 | 91.8393 | 52.5998 | 1.86074 / 23.01 | element 2 |
| 4 | 50.4963 | 17.5333 | 1.58913 / 61.09 | element 3 |
| 5 | -350.8209 | 196.737605 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 197.349 | mm | 0.789 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
