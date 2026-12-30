# Telephoto lens, 5 elements, 39.89 mm, f/2

- lens: US8345323B2/table-16
- source: US8345323B2
- example: Table 16, TABLE-US-00016 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.89
- f_number: 2
- half_field_deg: 10.45
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Image reading lens system and image
reading apparatus". It has 5 elements. The focal length is 39.89 mm at f/2, with a half field of
10.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 10.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.661 | 3.34 | 1.62033 / 63.4 | element 1 |
| 2 | 38.051 | 0.8 | air |  |
| 3 | -49.643 | 3 | 1.63003 / 35.7 | element 2 |
| 4 | 19.112 | 1.78 | air |  |
| 5 | 15.517 | 7.96 | 1.73234 / 54.7 | element 3 |
| 6 | -297.498 | 0.97 | air |  |
| 7 | 112.626 | 6.79 | 1.80811 / 46.6 | element 4 |
| 8 | -39.112 | 2.81 | air |  |
| 9 | -9.328 | 4.96 | 1.65803 / 39.7 | element 5 |
| 10 | -32.184 | 15.710189 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.89 | mm | 0.16 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
