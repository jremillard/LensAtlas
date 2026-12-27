# Camera lens, 10 elements, 2.707 mm, f/3.6

- lens: US10067314B2/example-3
- source: US10067314B2
- example: Numerical Example 3, TABLE-US-00013 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.707
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens system
and camera system including the lens system". It has 10 elements with spherical surfaces only. The
focal length is 2.707 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.473 | 2.3 | 1.80127 / 41.3 | element 1 |
| 2 | 13.707 | 6.445 | air |  |
| 3 | 135.801 | 1.1 | 1.62 / 63 | element 2 |
| 4 | 10.292 | 5 | air |  |
| 5 | -11.261 | 12 | 1.56943 / 65.2 | element 3 |
| 6 | -28.446 | 14.024 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 12.764 | 1.307 | 1.7412 / 27.5 | element 4 |
| 9 | -34.23 | 3.692 | air |  |
| 10 | -12.373 | 0.8 | 1.83562 / 27.6 | element 5 |
| 11 | 9.283 | 4.108 | 1.6241 / 62.5 | element 6 |
| 12 | -14.842 | 0.15 | air |  |
| 13 | 13.629 | 3.3 | 1.57831 / 64.8 | element 7 |
| 14 | -29.31 | 0.647 | air |  |
| 15 | -26.467 | 0.8 | 1.85 / 24 | element 8 |
| 16 | 15.777 | 3 | air |  |
| 17 | 11.113 | 1.75 | 1.59428 / 38.1 | element 9 |
| 18 | 11.871 | 1.104 | air |  |
| 19 | 11.783 | 7.598 | 1.72497 / 54 | element 10 |
| 20 | -11.03 | 2.376 | air |  |
| 21 | infinity | 2 | 1.5168 / 64.2 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.707 | mm | 0.0108 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
