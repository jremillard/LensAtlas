# Camera lens, 9 elements, 58.19 mm, f/2.48

- lens: US8917456B2/example-6
- source: US8917456B2
- example: Example 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.19
- f_number: 2.48
- half_field_deg: 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Medium telephoto lens and imaging device". It
has 9 elements with spherical surfaces only. The focal length is 58.19 mm at f/2.48, with a half
field of 13.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.4373 | 3.5 | 1.755 / 52.3 | element 1 |
| 2 | 617.7504 | 0.1 | air |  |
| 3 | 29 | 4 | 1.72916 / 54.7 | element 2 |
| 4 | 54.0884 | 0.1 | air |  |
| 5 | 17.6348 | 3.55 | 1.804 / 46.6 | element 3 |
| 6 | 35 | 1.96 | 1.8 / 29.8 | element 4 |
| 7 | 13.2126 | 4.2 | air |  |
| 8 | infinity | 2.6 | air | stop |
| 9 | -1779.0479 | 1 | 1.80518 / 25.4 | element 5 |
| 10 | 18 | 3.01 | 1.497 / 81.5 | element 6 |
| 11 | 28.124 | 2.62 | air |  |
| 12 | 30.9963 | 2.17 | 1.80518 / 25.4 | element 7 |
| 13 | -140.2612 | 1 | air |  |
| 14 | -99.1042 | 1 | 1.804 / 46.6 | element 8 |
| 15 | 26.7466 | 3 | air |  |
| 16 | 36.8747 | 4.8 | 1.713 / 53.9 | element 9 |
| 17 | -45.446 | 22.1 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.19 | mm | 0.233 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
