# Camera lens, 6 elements, 8.24 mm, f/1.24

- lens: US5513046A/embodiment-4
- source: US5513046A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.24
- f_number: 1.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Large aperture retrofocus lens". It
has 6 elements with spherical surfaces only. The focal length is 8.24 mm at f/1.24.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.817 | 3.51 | 1.8 / 46.6 | element 1 |
| 2 | 1013.893 | 0.15 | air |  |
| 3 | 7.348 | 1.67 | 1.49739 / 64.5 | element 2 |
| 4 | 3.667 | 2.59 | air |  |
| 5 | -7.654 | 4.99 | 1.8 / 41.8 | element 3 |
| 6 | -32.121 | 5.09 | air |  |
| 7 | 47.373 | 2.5 | 1.84666 / 23.8 | element 4 |
| 8 | 8.532 | 5.09 | 1.7063 / 54.6 | element 5 |
| 9 | -11.638 | 0.15 | air |  |
| 10 | 11.689 | 3.5 | 1.8 / 46.6 | element 6 |
| 11 | 92.079 | 1 | air |  |
| 12 | infinity | 4 | 1.5168 / 64.2 |  |
| 13 | infinity | 5.690691 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.24 | mm | 0.033 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the F-number is printed in the text, not in the lens table.
