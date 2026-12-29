# Camera lens, 8 elements, 35 mm, f/2.8

- lens: US4634235A/embodiment-6-with-auxiliary-lens
- source: US4634235A
- example: Embodiment 6, main lens and auxiliary lens, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Lens system capable of converting focal length
by addition of a lens". It has 8 elements with spherical surfaces only. The focal length is 35 mm at
f/2.8, with a half field of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.699 | 7 | 1.7725 / 49.62 | element 1 |
| 2 | 42.908 | 1.4 | air |  |
| 3 | -144.309 | 2.49 | 1.72825 / 28.32 | element 2 |
| 4 | 18.009 | 3.14 | air |  |
| 5 | 47.519 | 3.09 | 1.834 / 37.34 | element 3 |
| 6 | -71.59 | 0.5 | air |  |
| 7 | 22.968 | 1.57 | 1.8042 / 46.5 | element 4 |
| 8 | 73.435 | 1.19 | air |  |
| 9 | -23.357 | 1.09 | 1.5934 / 34.82 | element 5 |
| 10 | 32.28 | 0.88 | air |  |
| 11 | 879.22 | 2.66 | 1.7725 / 49.62 | element 6 |
| 12 | -20.18 | 0.1 | air |  |
| 13 | 39.623 | 1 | 1.6727 / 32.17 | element 7 |
| 14 | 23.481 | 1 | air |  |
| 15 | 34.982 | 2 | 1.755 / 52.33 | element 8 |
| 16 | 59.31 | 20.81102 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 6, main lens and auxiliary lens in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.8 | mm | 0.0832 | printed | lens table of Embodiment 6, main lens and auxiliary lens in text.md |

## Printed but not compared

- M = 2, the focal length of the main lens divided by this one.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
