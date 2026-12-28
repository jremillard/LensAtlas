# Wide-angle lens, 11 elements, 4.09 mm, f/1.85

- lens: US9638890B2/table-1
- source: US9638890B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 1.85
- half_field_deg: 49.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 4.09 mm at f/1.85, with a half
field of 49.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.33324 | 2.89 | 1.5168 / 64.2 | element 1 |
| 2 | 53.76621 | 0.1 | air |  |
| 3 | 16.66871 | 1 | 1.71299 / 53.87 | element 2 |
| 4 | 7.08951 | 2.69 | air |  |
| 5 | 19.08279 | 0.82 | 1.71299 / 53.87 | element 3 |
| 6 | 6.13314 | 3.47 | air |  |
| 7 | -12.37312 | 4.1 | 1.48749 / 70.24 | element 4 |
| 8 | -22.8016 | 0.15 | air |  |
| 9 | 26.76491 | 0.82 | 1.48749 / 70.24 | element 5 |
| 10 | 8.8636 | 1.09 | air |  |
| 11 | 24.23688 | 3.11 | 1.834 / 37.16 | element 6 |
| 12 | -24.23688 | 5.59 | air |  |
| 13 | infinity | 2.14 | air | stop |
| 14 | -28.29463 | 1.96 | 1.744 / 44.79 | element 7 |
| 15 | -10.43002 | 0.1 | air |  |
| 16 | 54.56991 | 2.74 | 1.48749 / 70.24 | element 8 |
| 17 | -7.744 | 1.22 | 1.84666 / 23.78 | element 9 |
| 18 | -19.35499 | 0.11 | air |  |
| 19 | 11.75932 | 2.43 | 1.90366 / 31.31 | element 10 |
| 20 | 7.515 | 3.21 | 1.497 / 81.54 | element 11 |
| 21 | -20.81916 | 6.77 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.996 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
