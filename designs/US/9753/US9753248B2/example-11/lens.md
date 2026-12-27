# Camera lens, 5 elements, 4.63 mm

- lens: US9753248B2/example-11
- source: US9753248B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 4.63 mm.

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
| 1 | 10.2043 | 1 | 1.713 / 53.9 | element 1 |
| 2 | 2.9204 | 2.5863 | air |  |
| 3 | 7.121 | 3.8014 | 1.8208 / 42.7 | element 2 |
| 4 | -6.4596 | 0.1 | air |  |
| 5 | infinity | 1.7999 | air | stop |
| 6 | -2.5073 | 0.75 | 1.6515 / 20.5 | element 3 |
| 7 | 9.5953 | 0.1501 | air |  |
| 8 | 8.832 | 1.7507 | 1.53389 / 56 | element 4 |
| 9 | -6.3666 | 0.2203 | air |  |
| 10 | 3.0645 | 1.7801 | 1.53389 / 56 | element 5 |
| 11 | infinity | 3.5 | air |  |
| 12 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.4888 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
