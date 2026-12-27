# Camera lens, 10 elements, 4.284 mm, f/3.6

- lens: US10067314B2/example-1
- source: US10067314B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.284
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens system
and camera system including the lens system". It has 10 elements with spherical surfaces only. The
focal length is 4.284 mm at f/3.6.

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
| 1 | 37.907 | 2.3 | 1.85 / 24 | element 1 |
| 2 | 15.576 | 6.154 | air |  |
| 3 | 52.06 | 1.1 | 1.725 / 54 | element 2 |
| 4 | 10.914 | 6.972 | air |  |
| 5 | -34.072 | 12 | 1.84191 / 25.4 | element 3 |
| 6 | -22.949 | 11.655 | air |  |
| 7 | infinity | 0.542 | air | stop |
| 8 | 21.58 | 4.749 | 1.82541 / 38.7 | element 4 |
| 9 | -20.934 | 3.242 | air |  |
| 10 | -9.636 | 0.8 | 1.84701 / 24.1 | element 5 |
| 11 | 14.033 | 4.969 | 1.68585 / 56.7 | element 6 |
| 12 | -14.694 | 0.15 | air |  |
| 13 | -961.724 | 2.677 | 1.66157 / 58.8 | element 7 |
| 14 | -21.012 | 0.15 | air |  |
| 15 | 22.674 | 0.8 | 1.85 / 24 | element 8 |
| 16 | 16 | 2.72 | air |  |
| 17 | 14.609 | 6.85 | 1.64559 / 60.3 | element 9 |
| 18 | -17.34 | 1.098 | air |  |
| 19 | -13.863 | 0.8 | 1.85 / 24 | element 10 |
| 20 | -13.129 | 1.431 | air |  |
| 21 | infinity | 1 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.284 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
