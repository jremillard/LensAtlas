# Wide-angle lens, 11 elements, 6.235 mm, f/1.94

- lens: US11086101B2/example-1
- source: US11086101B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.235
- f_number: 1.94
- half_field_deg: 45.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 6.235 mm at f/1.94, with a half
field of 45.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.13694 | 3.467 | 1.51633 / 64.14 | element 1 |
| 2 | 124.45732 | 0.2 | air |  |
| 3 | 23.0364 | 1.3 | 1.8919 / 37.13 | element 2 |
| 4 | 7.31853 | 3.712 | air |  |
| 5 | -135.32806 | 1.1 | 1.89201 / 38.8 | element 3 |
| 6 | 11.22917 | 3.748 | air |  |
| 7 | 14.46206 | 4.102 | 1.7086 / 44.63 | element 4 |
| 8 | -21.79582 | 0.2 | air |  |
| 9 | 43.5763 | 0.9 | 1.82909 / 45.09 | element 5 |
| 10 | 9.33435 | 1.07 | air |  |
| 11 | 25.47988 | 2.253 | 1.83363 / 23.32 | element 6 |
| 12 | -54.41039 | 4.616 | air |  |
| 13 | infinity | 5.5 | air | stop |
| 14 | 24.76426 | 3 | 1.65764 / 58.62 | element 7 |
| 15 | -19.26604 | 0.2 | air |  |
| 16 | 25.53764 | 0.92 | 1.79229 / 25.39 | element 8 |
| 17 | 10.82997 | 0.776 | air |  |
| 18 | 21.25506 | 5.01 | 1.7267 / 55.17 | element 9 |
| 19 | -8.94484 | 0.9 | 1.83814 / 26.53 | element 10 |
| 20 | -48.45378 | 0.805 | air |  |
| 21 | 62.60746 | 2.3 | 1.80783 / 47.22 | element 11 |
| 22 | -72.15691 | 5 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 6.513 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.235 | mm | 0.0249 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
