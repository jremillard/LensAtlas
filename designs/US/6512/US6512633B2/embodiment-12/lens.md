# Camera lens, 12 elements, 235 mm, f/2.88

- lens: US6512633B2/embodiment-12
- source: US6512633B2
- example: Embodiment 12, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 235
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., LTD from the patent "Optical system for compensation of image shake".
It has 12 elements with spherical surfaces only. The focal length is 235 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.961 | 12.8 | 1.4952 / 79.74 | element 1 |
| 2 | -293.44 | 0.3 | air |  |
| 3 | 82.779 | 11.6 | 1.4952 / 79.74 | element 2 |
| 4 | -12010.57 | 2 | air |  |
| 5 | -758.841 | 3 | 1.6815 / 36.64 | element 3 |
| 6 | 114.098 | 62.4 | air |  |
| 7 | -115.653 | 2 | 1.65446 / 33.86 | element 4 |
| 8 | -162.407 | 1.1 | air |  |
| 9 | 78.744 | 3.2 | 1.60311 / 60.74 | element 5 |
| 10 | 224.305 | 2.4 | air |  |
| 11 | -61349.691 | 5.2 | 1.71736 / 29.42 | element 6 |
| 12 | -55.995 | 1.5 | 1.60311 / 60.74 | element 7 |
| 13 | 212.138 | 2.5 | air |  |
| 14 | -146.785 | 1.4 | 1.67 / 57.07 | element 8 |
| 15 | 57.112 | 2 | air |  |
| 16 | 42.232 | 1.5 | 1.5834 / 30.23 | element 9 |
| 17 | 51.98 | 2 | air |  |
| 18 | 60.556 | 2 | 1.5834 / 30.23 | element 10 |
| 19 | 44.969 | 15.399 | air |  |
| 20 | infinity | 1.2 | air | stop |
| 21 | 293.167 | 5.6 | 1.60311 / 60.74 | element 11 |
| 22 | -33.317 | 1.3 | 1.65446 / 33.86 | element 12 |
| 23 | -65.959 | 24.6 | air |  |
| 24 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 57.382982 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 235 | mm | 0.94 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 10, 19 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
