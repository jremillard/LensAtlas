# Telephoto lens, 12 elements, 34.86 mm, f/1.79

- lens: US9851530B2/example-6
- source: US9851530B2
- example: Example 6, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.86
- f_number: 1.79
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 34.86 mm at f/1.79, with a half
field of 9.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.71086 | 3.011 | 1.72916 / 54.68 | element 1 |
| 2 | -178.68742 | 0.1 | air |  |
| 3 | 20.36708 | 1.299 | 1.80518 / 25.42 | element 2 |
| 4 | 12.43284 | 1.405 | air |  |
| 5 | 12.75924 | 4.746 | 1.89286 / 20.36 | element 3 |
| 6 | 13.6299 | 2.41 | air |  |
| 7 | -43.19334 | 1 | 1.84666 / 23.78 | element 4 |
| 8 | 34.42592 | 4.812 | air |  |
| 9 | -11.47912 | 2.218 | 1.84666 / 23.78 | element 5 |
| 10 | -34.33029 | 5.664 | 1.755 / 52.32 | element 6 |
| 11 | -16.03634 | 0.1 | air |  |
| 12 | 341.10278 | 2.22 | 2.00272 / 19.32 | element 7 |
| 13 | -63.8769 | 4.349 | air |  |
| 14 | infinity | 10.59 | air | stop |
| 15 | 30.24931 | 5.76 | 1.497 / 81.61 | element 8 |
| 16 | -38.2761 | 1.32 | 1.9165 / 31.6 | element 9 |
| 17 | -76.84832 | 16.21 | air |  |
| 18 | 23.06722 | 2.875 | 1.9165 / 31.6 | element 10 |
| 19 | 13.26606 | 4.977 | 1.497 / 81.54 | element 11 |
| 20 | 40.41625 | 2 | air |  |
| 21 | 24.86707 | 3 | 1.51633 / 64.14 | element 12 |
| 22 | 123.95097 | 2 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 7.518 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.86 | mm | 0.139 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
