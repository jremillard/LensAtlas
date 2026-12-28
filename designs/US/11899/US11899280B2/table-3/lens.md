# Camera lens, 12 elements, 25 mm, f/1.6

- lens: US11899280B2/table-3
- source: US11899280B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.6
- half_field_deg: 18.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Tamron Co., Ltd. from the patent "Optical system and imaging device". It has 12
elements with spherical surfaces only. The focal length is 25 mm at f/1.6, with a half field of
18.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90.774 | 1.2 | 1.801 / 34.97 | element 1 |
| 2 | 27.804 | 9.091 | air |  |
| 3 | 47.504 | 7.394 | 1.72 / 46.02 | element 2 |
| 4 | -40.398 | 4.449 | air |  |
| 5 | 24.335 | 3.315 | 1.859 / 22.73 | element 3 |
| 6 | 37.04 | 0.351 | air |  |
| 7 | 18.942 | 5.655 | 1.497 / 81.54 | element 4 |
| 8 | -136.703 | 0.8 | 1.6134 / 44.27 | element 5 |
| 9 | 13.033 | 5.655 | air |  |
| 10 | infinity | 4.832 | air | stop |
| 11 | -15.908 | 1.5 | 1.8548 / 24.8 | element 6 |
| 12 | 35.459 | 4.954 | 1.497 / 81.54 | element 7 |
| 13 | -18.095 | 0.15 | air |  |
| 14 | 55.112 | 1 | 1.801 / 34.97 | element 8 |
| 15 | 19.996 | 5.734 | 1.9053 / 35.04 | element 9 |
| 16 | -33.259 | 0.3 | air |  |
| 17 | 19.042 | 6.271 | 1.4388 / 94.94 | element 10 |
| 18 | -19.042 | 1 | 1.5174 / 52.2 | element 11 |
| 19 | 14.49 | 3.615 | air |  |
| 20 | 36.504 | 2.785 | 1.744 / 44.79 | element 12 |
| 21 | 325.761 | 14.82 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
