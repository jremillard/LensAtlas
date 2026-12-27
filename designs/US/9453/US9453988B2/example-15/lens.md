# Camera lens, 6 elements, 4.54 mm

- lens: US9453988B2/example-15
- source: US9453988B2
- example: Example 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.54 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9694 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.1572 | 2.70954 | air |  |
| 3 | 10.2261 | 3.35 | 1.804 / 46.6 | element 2 |
| 4 | -6.2078 | -0.1 | air |  |
| 5 | infinity | 1.46336 | air | stop |
| 6 | -46.5322 | 0.7 | 1.6336 / 23.6 | element 3 |
| 7 | 3.5526 | 0.6 | air |  |
| 8 | 5.2381 | 2.45993 | 1.53114 / 55.4 | element 4 |
| 9 | -6.923 | 0.18 | air |  |
| 10 | 6.1309 | 2.35 | 1.53114 / 55.4 | element 5 |
| 11 | -14.9534 | 0.72002 | air |  |
| 12 | -7.4084 | 0.7 | 1.6336 / 23.6 | element 6 |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.72831 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
