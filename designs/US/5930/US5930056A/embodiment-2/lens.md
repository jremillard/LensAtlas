# Camera lens, 6 elements, 68.1 mm

- lens: US5930056A/embodiment-2
- source: US5930056A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd from the patent "Gauss lens". It has 6 elements with spherical
surfaces only. The focal length is 68.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.023 | 5.18 | 1.713 / 53.84 | element 1 |
| 2 | 71.884 | 0.51 | air |  |
| 3 | 21.034 | 4.99 | 1.51633 / 64.15 | element 2 |
| 4 | 69.205 | 2 | 1.62004 / 36.26 | element 3 |
| 5 | 14.511 | 7.28 | air |  |
| 6 | infinity | 10.81 | air | stop |
| 7 | -14.008 | 2 | 1.68893 / 31.08 | element 4 |
| 8 | -31.797 | 4.22 | 1.713 / 53.84 | element 5 |
| 9 | -20.196 | 0.2 | air |  |
| 10 | -135.746 | 5.04 | 1.713 / 53.84 | element 6 |
| 11 | -31.151 | 42.281283 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.1 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
