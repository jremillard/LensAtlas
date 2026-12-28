# Camera lens, 9 elements, 100 mm, f/1.9

- lens: US9405095B2/example-3
- source: US9405095B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/1.9, with a half field of
12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.63712 | 14.331 | 1.70154 / 41.24 | element 1 |
| 2 | 2014.52281 | 0.133 | air |  |
| 3 | 53.9351 | 11.385 | 1.71299 / 53.87 | element 2 |
| 4 | 68.84798 | 2.906 | air |  |
| 5 | 54.93004 | 9.353 | 1.8061 / 33.27 | element 3 |
| 6 | 64.00342 | 1.854 | air |  |
| 7 | 124.15715 | 3.332 | 1.84666 / 23.78 | element 4 |
| 8 | 29.33479 | 23.493 | air |  |
| 9 | infinity | 12.556 | air | stop |
| 10 | -27.90285 | 2.013 | 1.58144 / 40.75 | element 5 |
| 11 | -2720.71456 | 11.605 | 1.71299 / 53.87 | element 6 |
| 12 | -37.01591 | 0.132 | air |  |
| 13 | 255.17819 | 4.433 | 1.744 / 44.78 | element 7 |
| 14 | -109.0286 | 14.799 | air |  |
| 15 | 162.9107 | 11.555 | 1.497 / 81.54 | element 8 |
| 16 | -90.89983 | 2.667 | 1.84666 / 23.78 | element 9 |
| 17 | -186.79591 | 37.332 | air |  |
| 18 | infinity | 1.333 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.267 | air |  |
| 20 | infinity | 1.733 | 1.5168 / 64.2 |  |
| 21 | infinity | 7.759 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
