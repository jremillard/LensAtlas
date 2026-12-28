# Camera lens, 8 elements, 12.03 mm, f/1.84

- lens: US9638891B2/example-3
- source: US9638891B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.03
- f_number: 1.84
- half_field_deg: 18.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 12.03 mm at f/1.84, with a half field of
18.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.73263 | 3.24 | 1.5168 / 64.2 | element 1 |
| 2 | -51.73263 | 0.29 | air |  |
| 3 | 10.59107 | 2.38 | 1.48749 / 70.24 | element 2 |
| 4 | 6.08406 | 5.73 | air |  |
| 5 | -7.03789 | 0.94 | 1.52249 / 59.83 | element 3 |
| 6 | 22.21004 | 0.61 | air |  |
| 7 | infinity | 5.2 | 1.71299 / 53.87 | element 4 |
| 8 | -12.4897 | 1.51 | air |  |
| 9 | infinity | 1.83 | air | stop |
| 10 | 228.26091 | 4.13 | 1.71299 / 53.87 | element 5 |
| 11 | -10.765 | 2.69 | 1.80518 / 25.42 | element 6 |
| 12 | -15.9808 | 0.13 | air |  |
| 13 | 13.8191 | 2.27 | 1.84666 / 23.78 | element 7 |
| 14 | 8.472 | 5 | 1.497 / 81.54 | element 8 |
| 15 | -131.46999 | 10.75 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.004 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.03 | mm | 0.0481 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
