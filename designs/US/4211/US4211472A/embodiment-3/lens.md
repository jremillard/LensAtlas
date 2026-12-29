# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4211472A/embodiment-3
- source: US4211472A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Wide angle objective lens system".
It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half
field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.023 | 5.5 | 1.62 / 36.3 | element 1 |
| 2 | 44.247 | 48.86 | air |  |
| 3 | 56.604 | 19 | 1.7495 / 50.4 | element 2 |
| 4 | -74.197 | 8 | 1.5407 / 46.9 | element 3 |
| 5 | 271.409 | 14 | air |  |
| 6 | -43.67 | 11 | 1.62 / 36.3 | element 4 |
| 7 | -49.934 | 0.52 | air |  |
| 8 | 340.221 | 16 | 1.4875 / 69.9 | element 5 |
| 9 | -35.042 | 6 | 1.8052 / 25.2 | element 6 |
| 10 | -61.699 | 17 | air |  |
| 11 | -34.746 | 5.5 | 1.62 / 36.3 | element 7 |
| 12 | -58.256 | 64.718573 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
