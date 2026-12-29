# Camera lens, 10 elements, 100 mm

- lens: US5159496A/table-7
- source: US5159496A
- example: Table 7, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Lens system with four meniscus
lenses made of anomalous dispersion glass". It has 10 elements with spherical surfaces only. The
focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: 11.76 behind surface 8, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.6 | 1.4 | 1.54695 | element 1 |
| 2 | 42.94 | 5.9 | 1.5072 | element 2 |
| 3 | -505.88 | 0.1 | air |  |
| 4 | 39.41 | 4.77 | 1.5072 | element 3 |
| 5 | 149.4 | 0.1 | air |  |
| 6 | 39.06 | 10 | 1.58258 | element 4 |
| 7 | 105.88 | 10 | 1.54695 | element 5 |
| 8 | 19.41 | 23.52 | air |  |
| 9 | -19.41 | 10 | 1.54695 | element 6 |
| 10 | -105.88 | 10 | 1.58258 | element 7 |
| 11 | -39.06 | 0.1 | air |  |
| 12 | -149.4 | 4.77 | 1.5072 | element 8 |
| 13 | -39.41 | 0.1 | air |  |
| 14 | 505.88 | 5.9 | 1.5072 | element 9 |
| 15 | -42.94 | 1.4 | 1.54695 | element 10 |
| 16 | -123.6 | 20.44128 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
