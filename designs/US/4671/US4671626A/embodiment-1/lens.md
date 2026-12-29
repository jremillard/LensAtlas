# Camera lens, 5 elements, 100 mm, f/1.83

- lens: US4671626A/embodiment-1
- source: US4671626A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.83
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements with spherical surfaces only. The focal length is 100 mm at f/1.83, with a half field of
23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.869 | 11 | 1.6968 / 56.47 | element 1 |
| 2 | 134.016 | 0.31 | air |  |
| 3 | 34.763 | 7.03 | 1.8052 / 25.43 | element 2 |
| 4 | 25.296 | 25.12 | air |  |
| 5 | -32.348 | 3.01 | 1.7618 / 26.55 | element 3 |
| 6 | 652.469 | 1.92 | air |  |
| 7 | -220.066 | 9.01 | 1.72 / 52.14 | element 4 |
| 8 | -48.461 | 0.31 | air |  |
| 9 | 344.304 | 9.99 | 1.805 / 40.97 | element 5 |
| 10 | -63.063 | 71.032476 | air | to the image |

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
