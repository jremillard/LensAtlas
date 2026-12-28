# Wide-angle lens, 11 elements, 6.231 mm, f/1.94

- lens: US11086101B2/example-3
- source: US11086101B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.231
- f_number: 1.94
- half_field_deg: 45.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 6.231 mm at f/1.94, with a half
field of 45.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.87585 | 2.35 | 1.7725 / 49.6 | element 1 |
| 2 | 10.26643 | 3.34 | air |  |
| 3 | 23.98787 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 10.6506 | 3.01 | air |  |
| 5 | infinity | 1.1 | 1.7725 / 49.6 | element 3 |
| 6 | 17.41308 | 3.97 | air |  |
| 7 | 20.84659 | 4.53 | 1.734 / 51.47 | element 4 |
| 8 | -20.84659 | 2.05 | air |  |
| 9 | 23.15832 | 1.31 | 1.70154 / 41.24 | element 5 |
| 10 | 7.83393 | 1.31 | air |  |
| 11 | 33.88908 | 4.32 | 1.84666 / 23.78 | element 6 |
| 12 | infinity | 5.81 | air |  |
| 13 | infinity | 4.77 | air | stop |
| 14 | 64.21094 | 3.53 | 1.7725 / 49.6 | element 7 |
| 15 | -15.56906 | 0.2 | air |  |
| 16 | 28.2834 | 0.87 | 1.58144 / 40.89 | element 8 |
| 17 | 11.27458 | 0.42 | air |  |
| 18 | 14.91348 | 5.72 | 1.48749 / 70.44 | element 9 |
| 19 | -9.644 | 0.88 | 1.84666 / 23.78 | element 10 |
| 20 | -43.60529 | 0.55 | air |  |
| 21 | 90.4584 | 3.1 | 1.7725 / 49.6 | element 11 |
| 22 | -26.98842 | 5 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 6.804 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.231 | mm | 0.0249 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
