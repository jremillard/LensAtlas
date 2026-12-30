# Camera lens, 10 elements, 157 mm, f/2.88

- lens: US6512633B2/embodiment-11
- source: US6512633B2
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 157
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., LTD from the patent "Optical system for compensation of image shake".
It has 10 elements with spherical surfaces only. The focal length is 157 mm at f/2.88.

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
| 1 | 72.427 | 7.5 | 1.4931 / 83.58 | element 1 |
| 2 | -1440.237 | 0.3 | air |  |
| 3 | 47.753 | 8 | 1.4931 / 83.58 | element 2 |
| 4 | 199.5 | 0.3 | air |  |
| 5 | 41.436 | 6.2 | 1.72 / 52.14 | element 3 |
| 6 | 85.513 | 1.6 | air |  |
| 7 | 147.036 | 4.4 | 1.721 / 33.4 | element 4 |
| 8 | 26.936 | 20 | air |  |
| 9 | infinity | 1.4 | air |  |
| 10 | -1169.071 | 3.237 | 1.7552 / 27.51 | element 5 |
| 11 | -32.754 | 2.428 | 1.7106 / 43.25 | element 6 |
| 12 | 45.98 | 5.568 | air |  |
| 13 | -70.516 | 2.428 | 1.58144 / 40.89 | element 7 |
| 14 | -169.359 | 9.33 | air |  |
| 15 | infinity | 6.922 | air |  |
| 16 | 64.851 | 3.965 | 1.48749 / 70.44 | element 8 |
| 17 | -71.659 | 22.296 | air |  |
| 18 | -34.293 | 1.6 | 1.72342 / 37.88 | element 9 |
| 19 | -270.051 | 2.872 | air |  |
| 20 | 119.655 | 4.09 | 1.7106 / 43.25 | element 10 |
| 21 | -60.701 | 27.994271 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 157 | mm | 0.628 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 9, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
