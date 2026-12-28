# Wide-angle lens, 11 elements, 4.094 mm, f/1.8

- lens: US9638890B2/example-4
- source: US9638890B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.094
- f_number: 1.8
- half_field_deg: 49.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 4.094 mm at f/1.8, with a half
field of 49.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.83411 | 2.741 | 1.51633 / 64.14 | element 1 |
| 2 | 89.60864 | 0.1 | air |  |
| 3 | 17.62935 | 1.75 | 1.80518 / 25.42 | element 2 |
| 4 | 5.69786 | 3.87 | air |  |
| 5 | -25.73877 | 1 | 1.63061 / 59.97 | element 3 |
| 6 | 6.89109 | 1.997 | air |  |
| 7 | 26.75278 | 5.01 | 1.73942 / 29.55 | element 4 |
| 8 | 5.3858 | 4.5 | 1.76904 / 27.9 | element 5 |
| 9 | -16.08917 | 0.1 | air |  |
| 10 | 379.80485 | 1.577 | 1.66072 / 32.91 | element 6 |
| 11 | -96.84457 | 3.321 | air |  |
| 12 | infinity | 2.237 | air | stop |
| 13 | -60.48376 | 3.018 | 1.48749 / 70.24 | element 7 |
| 14 | -5.9521 | 1.002 | 1.84666 / 23.78 | element 8 |
| 15 | -11.19595 | 0.2 | air |  |
| 16 | 21.24954 | 2.409 | 1.71299 / 53.87 | element 9 |
| 17 | -24.76665 | 0.1 | air |  |
| 18 | 11.29793 | 0.845 | 1.90366 / 31.31 | element 10 |
| 19 | 6.23711 | 3.572 | 1.497 / 81.54 | element 11 |
| 20 | infinity | 5 | air |  |
| 21 | infinity | 0.9 | 1.51633 / 64.14 |  |
| 22 | infinity | 2.422 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.094 | mm | 0.0164 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
