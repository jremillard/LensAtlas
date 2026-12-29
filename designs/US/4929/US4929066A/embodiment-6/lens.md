# Telephoto lens, 7 elements, 100 mm, f/8.3

- lens: US4929066A/embodiment-6
- source: US4929066A
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 7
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
optical system for large image size". It has 7 elements with spherical surfaces only. The focal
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
| 1 | infinity | 1 | 1.613 / 44.4 | element 1 |
| 2 | 25 | 3.6 | 1.613 / 58.5 | element 2 |
| 3 | -95.5 | 31 | air |  |
| 4 | -39.4 | 4.8 | 1.62 / 60.3 | element 3 |
| 5 | -15.5 | 1.8 | 1.613 / 44.4 | element 4 |
| 6 | 75.8 | 21.7 | air |  |
| 7 | -770 | 3.6 | 1.613 / 44.4 | element 5 |
| 8 | 141 | 12 | 1.694 / 53.8 | element 6 |
| 9 | -57.3 | 0.3 | air |  |
| 10 | 143.2 | 6.5 | 1.694 / 53.8 | element 7 |
| 11 | -394 | 118.571162 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 118.49 | mm | 0.474 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
