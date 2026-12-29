# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4477154A/example-3
- source: US4477154A
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic objective". It has 5 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.8 | 8.69 | 1.7725 / 49.6 | element 1 |
| 2 | 94.59 | 4.3 | air |  |
| 3 | -101.86 | 2.9 | 1.84666 / 23.9 | element 2 |
| 4 | 53.91 | 3.57 | air |  |
| 5 | -83 | 3.27 | 1.5927 / 35.3 | element 3 |
| 6 | -66.8 | 0.43 | air |  |
| 7 | 58.27 | 6.58 | 1.5927 / 35.3 | element 4 |
| 8 | -67.06 | 22.35 | air |  |
| 9 | -21.09 | 3.48 | 1.49171 / 57.4 | element 5 |
| 10 | -37 | 44.427164 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
