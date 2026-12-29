# Camera lens, 10 elements, 100 mm

- lens: US5159496A/table-8
- source: US5159496A
- example: Table 8, in text.md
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
- Stop: 10.4 behind surface 10, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110 | 1.3 | 1.54695 | element 1 |
| 2 | 37 | 0.5 | air |  |
| 3 | 37.5 | 7 | 1.5072 | element 2 |
| 4 | -390 | 0.1 | air |  |
| 5 | 40.15 | 5.3 | 1.5072 | element 3 |
| 6 | 440 | 0.1 | air |  |
| 7 | 41.2 | 7.5 | 1.58258 | element 4 |
| 8 | 150 | 5 | air |  |
| 9 | 270 | 7 | 1.54695 | element 5 |
| 10 | 19.25 | 20.8 | air |  |
| 11 | -19.25 | 7 | 1.54695 | element 6 |
| 12 | -270 | 5 | air |  |
| 13 | -150 | 7.5 | 1.58258 | element 7 |
| 14 | -41.2 | 0.1 | air |  |
| 15 | -440 | 5.3 | 1.5072 | element 8 |
| 16 | -40.15 | 0.1 | air |  |
| 17 | 390 | 7 | 1.5072 | element 9 |
| 18 | -37.5 | 0.5 | air |  |
| 19 | -37 | 1.3 | 1.54695 | element 10 |
| 20 | -110 | 8.865049 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
