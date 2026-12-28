# Camera lens, 9 elements, 16.133 mm, f/1.84

- lens: US10401593B2/example-8
- source: US10401593B2
- example: Example 8, TABLE-US-00020 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.133
- f_number: 1.84
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 16.133 mm at f/1.84, with a half field of
19.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.63461 | 3.2 | 1.51823 / 58.9 | element 1 |
| 2 | 12.78892 | 2.55 | air |  |
| 3 | infinity | 2.3 | 1.51742 / 52.43 | element 2 |
| 4 | 12.86389 | 5.555 | air |  |
| 5 | 26.84115 | 4.5 | 1.83481 / 42.72 | element 3 |
| 6 | -12.93232 | 1.589 | 1.6398 / 34.47 | element 4 |
| 7 | -78.66091 | 8.5 | air |  |
| 8 | infinity | 0.692 | air | stop |
| 9 | 12.01785 | 4.2 | 1.8515 / 40.78 | element 5 |
| 10 | 72.12516 | 0.34 | air |  |
| 11 | infinity | 1.591 | 1.76182 / 26.52 | element 6 |
| 12 | 9.28562 | 1.95 | air |  |
| 13 | 448.97458 | 5.311 | 1.6516 / 58.55 | element 7 |
| 14 | -8.05 | 1.493 | 2.00069 / 25.46 | element 8 |
| 15 | -16.93773 | 1.529 | air |  |
| 16 | 51.31113 | 2.9 | 1.95375 / 32.32 | element 9 |
| 17 | -51.31113 | 5 | air |  |
| 18 | infinity | 1 | 1.5168 / 64.2 |  |
| 19 | infinity | 6.857 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.133 | mm | 0.0645 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
