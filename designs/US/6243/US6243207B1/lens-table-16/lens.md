# Camera lens, 4 elements, 70.704 mm

- lens: US6243207B1/lens-table-16
- source: US6243207B1
- example: Lens table 16, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 70.704
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Display apparatus". It has 4 elements with
spherical surfaces only. The focal length is 70.704 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 40 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.90263 | 20.532074 | 1.549677 / 64.6446 | element 1 |
| 2 | -61.94314 | 4.44932 | 1.487 / 70.4 | element 2 |
| 3 | -142.84458 | 4.095881 | air |  |
| 4 | -280.44421 | 3 | 1.748102 / 36.2474 | element 3 |
| 5 | 41.5935 | 27.922724 | 1.487 / 70.4 | element 4 |
| 6 | -49.2929 | 40 | air |  |
| 7 | -75 | 0.077136 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70.704 | mm | 0.283 | printed | lens table of Lens table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
