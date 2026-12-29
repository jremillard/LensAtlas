# Telephoto lens, 6 elements, 100 mm, f/8.3

- lens: US4929066A/embodiment-5
- source: US4929066A
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8.3
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Telecentric image-forming
optical system for large image size". It has 6 elements with spherical surfaces only. The focal
length is 100 mm at f/8.3, with a half field of 11.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.3 | 1.62 / 60.3 | element 1 |
| 2 | -98.45 | 30.8 | air |  |
| 3 | -41 | 5 | 1.62 / 60.3 | element 2 |
| 4 | -18.45 | 1.8 | 1.613 / 37 | element 3 |
| 5 | 77.75 | 22.4 | air |  |
| 6 | -2100 | 3.8 | 1.651 / 38.2 | element 4 |
| 7 | 144 | 12.3 | 1.694 / 53.8 | element 5 |
| 8 | -58.45 | 0.6 | air |  |
| 9 | 144 | 6.8 | 1.694 / 53.8 | element 6 |
| 10 | -455.3 | 118.27496 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 118.38 | mm | 0.474 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
