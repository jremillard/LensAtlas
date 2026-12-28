# Wide-angle lens, 11 elements, 4.089 mm, f/1.8

- lens: US9638890B2/example-3
- source: US9638890B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.089
- f_number: 1.8
- half_field_deg: 49.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 4.089 mm at f/1.8, with a half
field of 49.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.43143 | 3.034 | 1.51633 / 64.14 | element 1 |
| 2 | 49.66266 | 0.1 | air |  |
| 3 | 16.43232 | 1.039 | 1.71299 / 53.87 | element 2 |
| 4 | 6.63415 | 2.683 | air |  |
| 5 | 17.56424 | 0.8 | 1.71299 / 53.87 | element 3 |
| 6 | 6.12874 | 3.103 | air |  |
| 7 | -13.47581 | 4.51 | 1.48749 / 70.24 | element 4 |
| 8 | -22.84891 | 0.1 | air |  |
| 9 | 19.48408 | 1.086 | 1.8 / 35.83 | element 5 |
| 10 | 9.99724 | 0.791 | air |  |
| 11 | 20.70216 | 4.282 | 1.90366 / 31.31 | element 6 |
| 12 | -28.6923 | 4.777 | air |  |
| 13 | infinity | 2.252 | air | stop |
| 14 | -21.368 | 2.317 | 1.71299 / 53.87 | element 7 |
| 15 | -10.60228 | 0.1 | air |  |
| 16 | 36.49841 | 2.626 | 1.618 / 63.33 | element 8 |
| 17 | -8.5002 | 1.104 | 1.88318 / 24.65 | element 9 |
| 18 | -24.86007 | 0.1 | air |  |
| 19 | 10.25621 | 1.675 | 1.89959 / 38.04 | element 10 |
| 20 | 7.05702 | 2.853 | 1.497 / 81.54 | element 11 |
| 21 | -50.72202 | 5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 2.695 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.089 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
