# Camera lens, 5 elements, 51 mm

- lens: US6512633B2/embodiment-4
- source: US6512633B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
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
It has 5 elements with spherical surfaces only. The focal length is 51 mm.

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
| 1 | 192.271 | 2.7 | 1.618 / 63.39 | element 1 |
| 2 | -186.992 | 0.15 | air |  |
| 3 | 15.777 | 3.25 | 1.81554 / 44.36 | element 2 |
| 4 | 53.203 | 0.7 | air |  |
| 5 | -427.449 | 1.2 | 1.6727 / 32.1 | element 3 |
| 6 | 13.983 | 4.057 | air |  |
| 7 | infinity | 3.2 | air | stop |
| 8 | -25.059 | 2.15 | 1.8205 / 43 | element 4 |
| 9 | -19.677 | 0.15 | air |  |
| 10 | 38.303 | 2.4 | 1.51728 / 69.43 | element 5 |
| 11 | 136.194 | 40.624717 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51 | mm | 0.204 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
