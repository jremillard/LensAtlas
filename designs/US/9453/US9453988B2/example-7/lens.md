# Camera lens, 6 elements, 4.88 mm

- lens: US9453988B2/example-7
- source: US9453988B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.422 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 3.1972 | 1.9 | air |  |
| 3 | 6.6724 | 4.10001 | 1.804 / 46.6 | element 2 |
| 4 | -6.4391 | -0.1 | air |  |
| 5 | infinity | 1.28207 | air |  |
| 6 | 17.0428 | 0.75 | 1.6336 / 23.6 | element 3 |
| 7 | 3.1446 | 0.58006 | air | stop |
| 8 | -14.9007 | 1.8 | 1.53391 / 55.9 | element 4 |
| 9 | -4.7 | 0.22 | air |  |
| 10 | 4.2 | 2 | 1.53391 / 55.9 | element 5 |
| 11 | -11.4732 | 0.75 | air |  |
| 12 | -7.9596 | 0.80001 | 1.6336 / 23.6 | element 6 |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 0.4 | 1.51618 / 64.2 |  |
| 15 | infinity | 0.10325 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
