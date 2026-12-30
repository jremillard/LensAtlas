# Telephoto lens, 5 elements, 43.4 mm, f/2

- lens: US8345323B2/table-10
- source: US8345323B2
- example: Table 10, TABLE-US-00010 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 43.4
- f_number: 2
- half_field_deg: 9.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Image reading lens system and image
reading apparatus". It has 5 elements. The focal length is 43.4 mm at f/2, with a half field of 9.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 9.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.458 | 5.87 | 1.62033 / 63.4 | element 1 |
| 2 | 48.007 | 0.88 | air |  |
| 3 | -39.847 | 2.66 | 1.63003 / 35.7 | element 2 |
| 4 | 18.292 | 1.18 | air |  |
| 5 | 17.869 | 8.28 | 1.71615 / 53.9 | element 3 |
| 6 | -82.942 | 0.38 | air |  |
| 7 | 96.049 | 7.21 | 1.83932 / 37.2 | element 4 |
| 8 | -60.441 | 5.16 | air |  |
| 9 | -10.923 | 6.02 | 1.65222 / 33.8 | element 5 |
| 10 | -30.927 | 15.207562 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43.4 | mm | 0.174 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
