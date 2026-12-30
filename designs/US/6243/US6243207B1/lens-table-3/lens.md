# Camera lens, 5 elements, 46.112 mm

- lens: US6243207B1/lens-table-3
- source: US6243207B1
- example: Lens table 3, in text.md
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
| 1 | 50.05161 | 19.201337 | 1.556786 / 64.1245 | element 1 |
| 2 | -42.93164 | 3 | 1.750946 / 32.0814 | element 2 |
| 3 | 3414.53698 | 0.1 | air |  |
| 4 | 38.22049 | 20.261766 | 1.487 / 70.4 | element 3 |
| 5 | -836.90401 | 13.906944 | air |  |
| 6 | 29.70857 | 6.730841 | 1.591505 / 61.8656 | element 4 |
| 7 | 183.26213 | 6.224333 | air |  |
| 8 | -30.65892 | 3 | 1.755 / 27.6 | element 5 |
| 9 | 91.55184 | 2.595622 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.112 | mm | 0.184 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
