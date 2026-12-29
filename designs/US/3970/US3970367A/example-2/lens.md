# Camera lens, 15 elements, 85 mm, f/4.5

- lens: US3970367A/example-2
- source: US3970367A
- example: Example 2, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 85 mm at f/4.5.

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
| 1 | 768.43 | 3 | 1.72151 / 29.24 | element 1 |
| 2 | 135.54 | 8.5 | 1.58913 / 61.11 | element 2 |
| 3 | -268.23 | 0.1 | air |  |
| 4 | 112.94 | 4.91 | 1.58913 / 61.11 | element 3 |
| 5 | 312.60436 | 2.8572 | air |  |
| 6 | infinity | 1.5 | 1.713 / 53.98 | element 4 |
| 7 | 69.033 | 5.5 | air |  |
| 8 | -83.735 | 1.5 | 1.713 / 53.98 | element 5 |
| 9 | 69.39 | 3.85 | 1.80518 / 25.43 | element 6 |
| 10 | -838.68202 | 81.89398 | air |  |
| 11 | 148.07 | 4.76 | 1.58913 / 61.11 | element 7 |
| 12 | -102.58 | 0.1 | air |  |
| 13 | 125.38 | 3.6 | 1.58913 / 61.11 | element 8 |
| 14 | -298.46 | 0.1 | air |  |
| 15 | 130.08 | 6.03 | 1.58913 / 61.11 | element 9 |
| 16 | -81.151 | 3 | 1.80518 / 25.43 | element 10 |
| 17 | 458.21296 | 10 | air |  |
| 18 | -73.716 | 3.9 | 1.60342 / 38.01 | element 11 |
| 19 | -27.189 | 1.4 | 1.64 / 60.25 | element 12 |
| 20 | -2064.3 | 4.96 | air |  |
| 21 | 22.985 | 4.88 | 1.58913 / 61.11 | element 13 |
| 22 | 36.947 | 1.81 | air |  |
| 23 | 117.48 | 1.6 | 1.66892 / 44.98 | element 14 |
| 24 | 25.006 | 5.84 | air |  |
| 25 | -152.69 | 3.5 | 1.51112 / 60.48 | element 15 |
| 26 | -35.19362 | 104.787046 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 5, 10, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
