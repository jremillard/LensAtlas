# Camera lens, 8 elements, 31 mm, f/3.6

- lens: US4634235A/embodiment-4-with-auxiliary-lens
- source: US4634235A
- example: Embodiment 4, main lens and auxiliary lens, in text.md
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
| 1 | 12.896 | 4.87 | 1.744 / 44.87 | element 1 |
| 2 | 33.58 | 1.05 | air |  |
| 3 | -71.215 | 1.35 | 1.7618 / 26.91 | element 2 |
| 4 | 13.303 | 1.87 | air |  |
| 5 | 34.441 | 2.8 | 1.834 / 37.34 | element 3 |
| 6 | -18.337 | 0.46 | air |  |
| 7 | -17.438 | 1.44 | 1.72342 / 37.99 | element 4 |
| 8 | -50.004 | 0.5 | air |  |
| 9 | 45.196 | 1.3 | 1.8061 / 40.74 | element 5 |
| 10 | -76.788 | 0.52 | air |  |
| 11 | -16.923 | 0.9 | 1.5934 / 34.82 | element 6 |
| 12 | 84.374 | 0.24 | air |  |
| 13 | -2804.47 | 2 | 1.7725 / 49.62 | element 7 |
| 14 | -18.142 | 0.1 | air |  |
| 15 | 39.302 | 1 | 1.5934 / 34.82 | element 8 |
| 16 | 20.357 | 20.028894 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31 | mm | 0.124 | printed | lens table of Embodiment 4, main lens and auxiliary lens in text.md |
| bf | paraxial focus from the last surface of the table |  | 20 | mm | 0.08 | printed | lens table of Embodiment 4, main lens and auxiliary lens in text.md |

## Printed but not compared

- M = 1.56, the focal length of the main lens divided by this one.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
