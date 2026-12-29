# Camera lens, 6 elements, 8.23 mm, f/1.24

- lens: US5513046A/embodiment-3
- source: US5513046A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.23
- f_number: 1.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Large aperture retrofocus lens". It
has 6 elements with spherical surfaces only. The focal length is 8.23 mm at f/1.24.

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
| 1 | 7.799 | 5.17 | 1.52 / 63.5 | element 1 |
| 2 | 40.172 | 0.5 | air |  |
| 3 | 15.059 | 0.8 | 1.63251 / 58.4 | element 2 |
| 4 | 3.496 | 4.46 | air |  |
| 5 | -3.175 | 1.39 | 1.52 / 63.5 | element 3 |
| 6 | -3.76 | 4.61 | air |  |
| 7 | 26.869 | 2.5 | 1.84666 / 23.8 | element 4 |
| 8 | 7.869 | 4.67 | 1.6871 / 55.6 | element 5 |
| 9 | -11.422 | 0.15 | air |  |
| 10 | 11.139 | 1.84 | 1.68869 / 55.5 | element 6 |
| 11 | 73.74 | 1 | air |  |
| 12 | infinity | 4 | 1.5168 / 64.2 |  |
| 13 | infinity | 5.719742 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.23 | mm | 0.0329 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the F-number is printed in the text, not in the lens table.
