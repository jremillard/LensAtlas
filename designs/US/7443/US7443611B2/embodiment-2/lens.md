# Camera lens, 4 elements, 1 mm

- lens: US7443611B2/embodiment-2
- source: US7443611B2
- example: Embodiment 2, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens". It has 4 elements with
spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5967 | 0.15526 | 1.754999 / 52.3 | element 1 |
| 2 | 3.522 | 0.00494 | air | stop |
| 3 | infinity | 0.05273 | air |  |
| 4 | 1.7077 | 0.14773 | 1.92286 / 19 | element 2 |
| 5 | 0.8033 | 0.14826 | air |  |
| 6 | -0.5427 | 0.1492 | 1.508692 / 56 | element 3 |
| 7 | -0.3636 | 0.05441 | air |  |
| 8 | 0.5036 | 0.16305 | 1.508692 / 56 | element 4 |
| 9 | 0.3724 | 0.17405 | air |  |
| 10 | infinity | 0.07458 | 1.51633 / 64 |  |
| 11 | infinity | 0.1564 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.9302288 | mm | 0.00744 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.7831481 | mm | 0.0143 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
