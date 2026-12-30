# Camera lens, 6 elements, 1.48 mm

- lens: US3989349A/table-3
- source: US3989349A
- example: Table III in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.48
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Karl Vockenhuber and Raimund Hauser from the patent "Reflex finder". It has 6
elements with spherical surfaces only. The focal length is 1.48 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.18 | 0.21 | 1.717 / 48 | element 1 |
| 2 | -3.655 | 0.01 | air |  |
| 3 | 0.955 | 0.42 | 1.657 / 36.7 | element 2 |
| 4 | -1.513 | 0.17 | 1.805 / 25.4 | element 3 |
| 5 | 2.066 | 0.08 | air |  |
| 6 | -2.166 | 0.76 | 1.847 / 23.8 | element 4 |
| 7 | 1.064 | 0.15 | air |  |
| 8 | 5.136 | 0.23 | 1.713 / 53.8 | element 5 |
| 9 | -1.036 | 0.01 | air |  |
| 10 | 0.922 | 0.23 | 1.658 / 57.3 | element 6 |
| 11 | -12.883 | 0.2863799 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.48 | mm | 0.00592 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is only the basic lens (groups III and IV) of the zoom lens of table 1. The patent gives it
  as another choice for surfaces 12 to 22 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
