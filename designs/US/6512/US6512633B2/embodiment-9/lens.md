# Camera lens, 8 elements, 80 mm

- lens: US6512633B2/embodiment-9
- source: US6512633B2
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., LTD from the patent "Optical system for compensation of image shake".
It has 8 elements with spherical surfaces only. The focal length is 80 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -124.833 | 2.56 | 1.51823 / 58.96 | element 1 |
| 2 | -84.135 | 0.12 | air |  |
| 3 | 40.481 | 4 | 1.691 / 54.75 | element 2 |
| 4 | -827.068 | 0.12 | air |  |
| 5 | 19.079 | 4.4 | 1.691 / 54.75 | element 3 |
| 6 | 53.204 | 0.248 | air |  |
| 7 | 68.838 | 2 | 1.74 / 31.72 | element 4 |
| 8 | 15.269 | 4 | air |  |
| 9 | -507.007 | 2 | 1.6968 / 56.47 | element 5 |
| 10 | 57.436 | 3.2 | air |  |
| 11 | infinity | 3.76 | air | stop |
| 12 | -21.951 | 2.704 | 1.834 / 37.05 | element 6 |
| 13 | -22.564 | 23.623 | air |  |
| 14 | -19.415 | 2.24 | 1.80741 / 31.59 | element 7 |
| 15 | -22.355 | 0.12 | air |  |
| 16 | 256.8 | 3.2 | 1.5817 / 69.75 | element 8 |
| 17 | -46.817 | 34.84955 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80 | mm | 0.32 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focusing: the table is for an object at infinity. For an object at 209.774 in front of surface 1
  (magnification -0.5) the patent prints 16.66 behind surface 8 and 17.473 behind surface 13.
- Focusing: the table is for an object at infinity. For an object at 129.885 in front of surface 1
  (magnification -1) the patent prints 27.605 behind surface 8 and 1.25 behind surface 13.
