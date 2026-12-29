# Camera lens, 8 elements, 1 mm, f/2

- lens: US4258980A/table-6
- source: US4258980A
- example: Table 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Vivitar Corporation from the patent "Retrofocus lens". It has 8 elements with
spherical surfaces only. The focal length is 1 mm at f/2, with a half field of 42 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d8 | d16 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 42 | infinity | 0.201 | 1.594874 |
| 2 | not given | not given | not given | 9.6091 | 0.18 | 1.69694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.153 | 0.203 | 1.487 / 70.4 | element 1 |
| 2 | 17.462 | 0.004 | air |  |
| 3 | 1.481 | 0.082 | 1.697 / 55.5 | element 2 |
| 4 | 0.52 | 0.368 | air |  |
| 5 | 1.513 | 0.061 | 1.487 / 70.4 | element 3 |
| 6 | 0.547 | 0.163 | air |  |
| 7 | 1.231 | 0.225 | 1.753 / 27.3 | element 4 |
| 8 | -7.445 | d8 | air |  |
| 9 | infinity | 0.225 | 1.669 / 57.6 | element 5 |
| 10 | -0.758 | 0.065 | air |  |
| 11 | -0.877 | 0.174 | 1.805 / 25.5 | element 6 |
| 12 | 2.056 | 0.057 | air |  |
| 13 | -6.073 | 0.169 | 1.607 / 61.7 | element 7 |
| 14 | -0.836 | 0.004 | air |  |
| 15 | 4.717 | 0.154 | 1.64 / 60.2 | element 8 |
| 16 | -1.71 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the first element of the rear group. Its distance is not
  printed.
- Position 2 is the setting for a magnification of 1:10 (Table 7 of the patent). Its object distance
  is not printed; 9.6091 was calculated from the magnification.
