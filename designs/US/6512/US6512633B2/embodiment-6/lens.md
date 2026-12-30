# Camera lens, 7 elements, 51 mm

- lens: US6512633B2/embodiment-6
- source: US6512633B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., LTD from the patent "Optical system for compensation of image shake".
It has 7 elements with spherical surfaces only. The focal length is 51 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.718 | 2.7 | 1.741 / 52.65 | element 1 |
| 2 | -443.815 | 0.15 | air |  |
| 3 | 14.829 | 3.25 | 1.81554 / 44.36 | element 2 |
| 4 | 38.488 | 0.7 | air |  |
| 5 | 62.657 | 1.2 | 1.6727 / 32.1 | element 3 |
| 6 | 12.139 | 4.057 | air |  |
| 7 | infinity | 3.2 | air | stop |
| 8 | -12.68 | 2.15 | 1.8335 / 21 | element 4 |
| 9 | -15.782 | 0.15 | air |  |
| 10 | -109.678 | 2.4 | 1.6968 / 55.53 | element 5 |
| 11 | -23.526 | 1 | air |  |
| 12 | 612.119 | 1 | 1.72 / 50.31 | element 6 |
| 13 | -122.054 | 1 | 1.74 / 28.26 | element 7 |
| 14 | 367.238 | 38.002203 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51 | mm | 0.204 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
