# Camera lens, 8 elements, 31 mm, f/3.6

- lens: US4634235A/embodiment-3-with-auxiliary-lens
- source: US4634235A
- example: Embodiment 3, main lens and auxiliary lens, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31
- f_number: 3.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Lens system capable of converting focal length
by addition of a lens". It has 8 elements with spherical surfaces only. The focal length is 31 mm at
f/3.6, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.233 | 4.84 | 1.744 / 44.87 | element 1 |
| 2 | 35.154 | 1.1 | air |  |
| 3 | -92.231 | 1.42 | 1.7618 / 26.91 | element 2 |
| 4 | 12.86 | 1.87 | air |  |
| 5 | 32.293 | 3.07 | 1.834 / 37.34 | element 3 |
| 6 | -14.405 | 1.49 | 1.72342 / 37.99 | element 4 |
| 7 | -70.229 | 0.5 | air |  |
| 8 | 42.287 | 1.3 | 1.8061 / 40.74 | element 5 |
| 9 | -76.972 | 0.5 | air |  |
| 10 | -17.164 | 0.9 | 1.5934 / 34.82 | element 6 |
| 11 | 62.261 | 0.3 | air |  |
| 12 | 3999.342 | 2 | 1.7725 / 49.62 | element 7 |
| 13 | -18.493 | 0.1 | air |  |
| 14 | 40.652 | 1 | 1.5934 / 34.82 | element 8 |
| 15 | 21.31 | 20.504408 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31 | mm | 0.124 | printed | lens table of Embodiment 3, main lens and auxiliary lens in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.5 | mm | 0.082 | printed | lens table of Embodiment 3, main lens and auxiliary lens in text.md |

## Printed but not compared

- M = 1.56, the focal length of the main lens divided by this one.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
