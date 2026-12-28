# Wide-angle lens, 10 elements, 4.096 mm, f/1.84

- lens: US9638890B2/example-5
- source: US9638890B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.096
- f_number: 1.84
- half_field_deg: 48.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements with spherical surfaces only. The focal length is 4.096 mm at f/1.84, with a half
field of 48.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.08156 | 2.504 | 1.51633 / 64.14 | element 1 |
| 2 | 149.89535 | 0.122 | air |  |
| 3 | 16.89654 | 1.82 | 1.80518 / 25.42 | element 2 |
| 4 | 5.58217 | 3.206 | air |  |
| 5 | -149.51251 | 0.8 | 1.62041 / 60.29 | element 3 |
| 6 | 6.55509 | 4.179 | air |  |
| 7 | 40.75878 | 5.01 | 1.48749 / 70.24 | element 4 |
| 8 | 9.37897 | 4.5 | 1.8061 / 33.27 | element 5 |
| 9 | -25.05255 | 3.179 | air |  |
| 10 | infinity | 1.474 | air | stop |
| 11 | 72.98676 | 3.968 | 1.48749 / 70.24 | element 6 |
| 12 | -5.7642 | 0.8 | 1.84666 / 23.78 | element 7 |
| 13 | -14.45572 | 0.2 | air |  |
| 14 | 19.07047 | 2.805 | 1.71299 / 53.87 | element 8 |
| 15 | -26.89149 | 0.1 | air |  |
| 16 | 12.02229 | 0.872 | 1.90366 / 31.31 | element 9 |
| 17 | 6.0789 | 2.796 | 1.497 / 81.54 | element 10 |
| 18 | -48.38604 | 5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.1 | air |  |
| 21 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 22 | infinity | 2.339 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.096 | mm | 0.0164 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
