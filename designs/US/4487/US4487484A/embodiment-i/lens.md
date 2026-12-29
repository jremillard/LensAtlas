# Camera lens, 4 elements, 1 mm, f/2.9

- lens: US4487484A/embodiment-i
- source: US4487484A
- example: Embodiment I, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.9
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Behind-stop Tesser type lens system". It
has 4 elements with spherical surfaces only. The focal length is 1 mm at f/2.9, with a half field of
30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3546 | 0.1354 | 1.7725 / 49.66 | element 1 |
| 2 | 0.9671 | 0.0305 | air |  |
| 3 | -1.3861 | 0.0458 | 1.68893 / 31.08 | element 2 |
| 4 | 0.3166 | 0.0349 | air |  |
| 5 | 1.9547 | 0.0232 | 1.5927 / 35.29 | element 3 |
| 6 | 0.3403 | 0.0817 | 1.8061 / 40.95 | element 4 |
| 7 | -0.7744 | 0.77054 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
