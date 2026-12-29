# Camera lens, 8 elements, 1 mm, f/2

- lens: US4258980A/table-1
- source: US4258980A
- example: Table 1, in text.md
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
| 1 | 1 | 2 | 42 | infinity | 0.155 | 1.596899 |
| 2 | not given | not given | not given | 9.6213 | 0.135 | 1.697976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.752 | 0.167 | 1.697 / 55.5 | element 1 |
| 2 | 10.49 | 0.008 | air |  |
| 3 | 1.421 | 0.082 | 1.697 / 55.5 | element 2 |
| 4 | 0.53 | 0.387 | air |  |
| 5 | 1.34 | 0.061 | 1.603 / 60.7 | element 3 |
| 6 | 0.58 | 0.176 | air |  |
| 7 | 1.032 | 0.245 | 1.717 / 29.5 | element 4 |
| 8 | -9.947 | d8 | air |  |
| 9 | infinity | 0.221 | 1.603 / 60.7 | element 5 |
| 10 | -0.799 | 0.101 | air |  |
| 11 | -0.78 | 0.074 | 1.805 / 25.5 | element 6 |
| 12 | 2.379 | 0.069 | air |  |
| 13 | -2.431 | 0.169 | 1.64 / 60.2 | element 7 |
| 14 | -0.741 | 0.008 | air |  |
| 15 | 4.377 | 0.161 | 1.64 / 60.2 | element 8 |
| 16 | -1.385 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.5969). The
  patent means something else, or the number was misread.
- The patent calls the focal length used here "Fo".
- Stop: the text says that it is behind the first element of the rear group. Its distance is not
  printed.
- Position 2 is the setting for a magnification of 1:10 (Table 7 of the patent). Its object distance
  is not printed; 9.6213 was calculated from the magnification.
