# Camera lens, 5 elements, 46.112 mm

- lens: US6243207B1/lens-table-12
- source: US6243207B1
- example: Lens table 12, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.112
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Display apparatus". It has 5 elements with
spherical surfaces only. The focal length is 46.112 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 35 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.12941 | 16.680182 | 1.614935 / 54.107 | element 1 |
| 2 | -46.27543 | 3 | 1.753322 / 29.2884 | element 2 |
| 3 | 308.46978 | 0.1 | air |  |
| 4 | 38.05458 | 13.868119 | 1.487 / 70.4 | element 3 |
| 5 | 293.50877 | 20.101568 | air |  |
| 6 | 28.03696 | 8.406043 | 1.675762 / 51.4159 | element 4 |
| 7 | 125.69552 | 6.342776 | air |  |
| 8 | -36.16103 | 3 | 1.755 / 27.6 | element 5 |
| 9 | 29279.63461 | 3.516729 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.112 | mm | 0.184 | printed | lens table of Lens table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
