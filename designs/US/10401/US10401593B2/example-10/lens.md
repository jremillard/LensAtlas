# Camera lens, 9 elements, 16.463 mm, f/1.83

- lens: US10401593B2/example-10
- source: US10401593B2
- example: Example 10, TABLE-US-00024 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.463
- f_number: 1.83
- half_field_deg: 19.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 16.463 mm at f/1.83, with a half field of
19.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.00636 | 3 | 2.00272 / 19.32 | element 1 |
| 2 | 12.49794 | 2.8 | air |  |
| 3 | -751.82818 | 2 | 1.5168 / 64.2 | element 2 |
| 4 | 12.48453 | 5.428 | air |  |
| 5 | 25.26094 | 4.5 | 1.816 / 46.62 | element 3 |
| 6 | -14.46937 | 2.01 | 1.51742 / 52.43 | element 4 |
| 7 | -141.14259 | 8 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 10.99825 | 3.5 | 1.8042 / 46.5 | element 5 |
| 10 | 22.37588 | 1.3 | air |  |
| 11 | -218.9808 | 1 | 1.72825 / 28.32 | element 6 |
| 12 | 10.27456 | 1.8 | air |  |
| 13 | 62.9512 | 5.21 | 1.59522 / 67.73 | element 7 |
| 14 | -8.1 | 1.2 | 2.00069 / 25.46 | element 8 |
| 15 | -13.2864 | 0.1 | air |  |
| 16 | 26.60961 | 3 | 1.881 / 40.14 | element 9 |
| 17 | 281.3361 | 5 | air |  |
| 18 | infinity | 1 | 1.5168 / 64.2 |  |
| 19 | infinity | 7.853 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.463 | mm | 0.0659 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
