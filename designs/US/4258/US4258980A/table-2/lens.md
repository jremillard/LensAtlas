# Camera lens, 8 elements, 1 mm, f/2

- lens: US4258980A/table-2
- source: US4258980A
- example: Table 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Vivitar Corporation from the patent "Retrofocus lens". It has 8 elements with
spherical surfaces only. The focal length is 1 mm at f/2, with a half field of 36 degrees. The table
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
| 1 | 1 | 2 | 36 | infinity | 0.132 | 1.368831 |
| 2 | not given | not given | not given | 9.7577 | 0.116 | 1.469561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.976 | 0.154 | 1.517 / 64.2 | element 1 |
| 2 | 10.526 | 0.007 | air |  |
| 3 | 0.794 | 0.07 | 1.678 / 55.5 | element 2 |
| 4 | 0.401 | 0.203 | air |  |
| 5 | 2.113 | 0.056 | 1.487 / 70.4 | element 3 |
| 6 | 0.717 | 0.182 | air |  |
| 7 | 0.878 | 0.193 | 1.755 / 27.5 | element 4 |
| 8 | 4.104 | d8 | air |  |
| 9 | infinity | 0.193 | 1.64 / 60.2 | element 5 |
| 10 | -0.69 | 0.085 | air |  |
| 11 | -0.591 | 0.053 | 1.805 / 25.5 | element 6 |
| 12 | 2.583 | 0.066 | air |  |
| 13 | -1.341 | 0.14 | 1.658 / 57.3 | element 7 |
| 14 | -0.61 | 0.007 | air |  |
| 15 | 3.089 | 0.193 | 1.697 / 55.5 | element 8 |
| 16 | -1.236 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.36883). The
  patent means something else, or the number was misread.
- The patent calls the focal length used here "Fo".
- Stop: the text says that it is behind the first element of the rear group. Its distance is not
  printed.
- Position 2 is the setting for a magnification of 1:10 (Table 7 of the patent). Its object distance
  is not printed; 9.7577 was calculated from the magnification.
