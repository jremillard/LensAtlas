# Camera lens, 6 elements, 35 mm, f/3.51

- lens: US4634235A/embodiment-7-with-auxiliary-lens
- source: US4634235A
- example: Embodiment 7, main lens and auxiliary lens, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 3.51
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Lens system capable of converting focal length
by addition of a lens". It has 6 elements with spherical surfaces only. The focal length is 35 mm at
f/3.51, with a half field of 31.7 degrees.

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
| 1 | 13.405 | 5 | 1.7725 / 49.62 | element 1 |
| 2 | 29.827 | 1.22 | air |  |
| 3 | -106.714 | 1.14 | 1.72825 / 28.32 | element 2 |
| 4 | 13.08 | 1.93 | air |  |
| 5 | 34.652 | 3.77 | 1.834 / 37.34 | element 3 |
| 6 | -49.003 | 0.5 | air |  |
| 7 | 17.948 | 1.5 | 1.7725 / 49.62 | element 4 |
| 8 | 35.98 | 0.5 | air |  |
| 9 | -178.014 | 0.9 | 1.5934 / 34.82 | element 5 |
| 10 | 19.426 | 1.1 | air |  |
| 11 | -438.739 | 1.5 | 1.755 / 52.33 | element 6 |
| 12 | -32.278 | 23.215355 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 7, main lens and auxiliary lens in text.md |
| bf | paraxial focus from the last surface of the table |  | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 7, main lens and auxiliary lens in text.md |

## Printed but not compared

- M = 1.43, the focal length of the main lens divided by this one.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
