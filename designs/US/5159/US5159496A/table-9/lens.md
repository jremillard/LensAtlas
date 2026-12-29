# Camera lens, 10 elements, 100 mm

- lens: US5159496A/table-9
- source: US5159496A
- example: Table 9, in text.md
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
- Stop: 14 behind surface 8, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.85 | 4.22 | 1.50526 | element 1 |
| 2 | 431.24 | 0.12 | air |  |
| 3 | 58.5 | 4.22 | 1.50526 | element 2 |
| 4 | 431.24 | 0.12 | air |  |
| 5 | 30.22 | 2.41 | 1.56508 | element 3 |
| 6 | 19.9 | 12.67 | 1.57899 | element 4 |
| 7 | 105.55 | 1.8 | 1.54221 | element 5 |
| 8 | 19.66 | 28 | air |  |
| 9 | -19.66 | 1.8 | 1.54221 | element 6 |
| 10 | -105.55 | 12.67 | 1.57899 | element 7 |
| 11 | -19.9 | 2.41 | 1.56508 | element 8 |
| 12 | -30.22 | 0.12 | air |  |
| 13 | -431.24 | 4.22 | 1.50526 | element 9 |
| 14 | -58.5 | 0.12 | air |  |
| 15 | -431.24 | 4.22 | 1.50526 | element 10 |
| 16 | -165.85 | 37.183265 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
