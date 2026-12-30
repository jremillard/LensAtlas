# Telephoto lens, 5 elements, 39.75 mm, f/2

- lens: US8345323B2/table-4
- source: US8345323B2
- example: Table 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.75
- f_number: 2
- half_field_deg: 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Image reading lens system and image
reading apparatus". It has 5 elements. The focal length is 39.75 mm at f/2, with a half field of
10.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 10.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.179 | 3 | 1.71615 / 53.9 | element 1 |
| 2 | 66.033 | 0.45 | air |  |
| 3 | -42.266 | 1.64 | 1.62409 / 36.3 | element 2 |
| 4 | 16.111 | 2.87 | air |  |
| 5 | 21.030 | 7.95 | 1.62287 / 60.3 | element 3 |
| 6 | -30.227 | 0.22 | air |  |
| 7 | -260.389 | 7.67 | 1.75844 / 52.3 | element 4 |
| 8 | -35.089 | 4.89 | air |  |
| 9 | -12.146 | 4.99 | 1.61669 / 44.3 | element 5 |
| 10 | -110.120 | 15.21285 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.75 | mm | 0.159 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
