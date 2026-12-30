# Camera lens, 5 elements, 8.72 mm, f/2

- lens: US7746572B2/example-4
- source: US7746572B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.72
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and image pickup apparatus". It
has 5 elements. The focal length is 8.72 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.79 | 1.21 | 1.5168 / 64.2 | element 1 |
| 2 | 3.83 | 1.9 | air |  |
| 3 | 10.82 | 0.82 | 1.7550 / 52.3 | element 2 |
| 4 | 16.66 | 2.39 | air |  |
| 5 | -5.99 | 3.5 | 1.8340 / 37.2 | element 3 |
| 6 | -6.15 | 1 | air |  |
| 7 | 11.51 | 3.91 | 1.7725 / 49.6 | element 4 |
| 8 | -5.60 | 1.5 | 1.8467 / 23.8 | element 5 |
| 9 | -44.10 | 8.28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.72 | mm | 0.0349 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 6, 7,
  8, 9, 10.
