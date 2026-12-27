# Camera lens, 5 elements, 4.39 mm

- lens: US8670192B2/example-10
- source: US8670192B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 4.39 mm.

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
| 1 | -22.3614 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.2384 | 2.1398 | air |  |
| 3 | 7.6293 | 3.4858 | 1.804 / 46.6 | element 2 |
| 4 | -6.5984 | 0.9013 | air |  |
| 5 | infinity | 1.8113 | air | stop |
| 6 | -3.052 | 0.7 | 1.61396 / 25.5 | element 3 |
| 7 | 6.9639 | 0.15 | air |  |
| 8 | 4.6065 | 1.7582 | 1.53389 / 56 | element 4 |
| 9 | -5.3413 | 0.2 | air |  |
| 10 | 5.8964 | 1.682 | 1.53389 / 56 | element 5 |
| 11 | -16.6937 | 4 | air |  |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.7139 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
