# Reproduction lens, 6 elements, 100 mm, f/4.5

- lens: US5285319A/embodiment-5
- source: US5285319A
- example: Embodiment 5, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Scanner lens for reading". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of
19.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.273 | 6.4 | 1.713 / 53.8 | element 1 |
| 2 | 97.301 | 3.18 | air |  |
| 3 | 34.585 | 6.8 | 1.726 / 53.6 | element 2 |
| 4 | 187.157 | 1.94 | 1.6765 / 37.5 | element 3 |
| 5 | 23.275 | 26.97 | air |  |
| 6 | -21.121 | 1.95 | 1.72047 / 34.7 | element 4 |
| 7 | -93.612 | 6.37 | 1.755 / 52.3 | element 5 |
| 8 | -28.51 | 2.26 | air |  |
| 9 | -142.613 | 5.52 | 1.7725 / 49.6 | element 6 |
| 10 | -49.416 | 65.245702 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 104 | mm | 0.832 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
