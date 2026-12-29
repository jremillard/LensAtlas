# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4211472A/embodiment-1
- source: US4211472A
- example: Embodiment 1, in text.md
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
| 1 | 157.331 | 5.5 | 1.5346 / 43.4 | element 1 |
| 2 | 56.989 | 19.76 | air |  |
| 3 | 50.896 | 15.02 | 1.7745 / 50.6 | element 2 |
| 4 | -173.616 | 5.75 | 1.6158 / 37 | element 3 |
| 5 | 170.107 | 13.61 | air |  |
| 6 | -31.552 | 7.08 | 1.7043 / 36.3 | element 4 |
| 7 | -37.691 | 0.42 | air |  |
| 8 | -450.753 | 6.23 | 1.8074 / 31.4 | element 5 |
| 9 | 64.408 | 16.48 | 1.783 / 47.7 | element 6 |
| 10 | -60.187 | 14.02 | air |  |
| 11 | -33.494 | 5.5 | 1.6169 / 36.3 | element 7 |
| 12 | -58.576 | 62.073223 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
