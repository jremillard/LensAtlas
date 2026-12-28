# Telephoto lens, 15 elements, 146.205 mm, f/2.91

- lens: US8976458B2/embodiment-2
- source: US8976458B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 146.205
- f_number: 2.91
- half_field_deg: 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner
focus lens system, interchangeable lens apparatus and camera system". It has 15 elements with
spherical surfaces only. The focal length is 146.205 mm at f/2.91, with a half field of 4.22
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2181 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.1254 | 5.871 | 1.84666 / 23.8 | element 1 |
| 2 | 160.8363 | 12.9036 | air |  |
| 3 | 56.2826 | 3.9201 | 1.497 / 81.6 | element 2 |
| 4 | 120.1215 | 0.2 | air |  |
| 5 | 38.2059 | 6.7907 | 1.59349 / 67 | element 3 |
| 6 | 763.5973 | 1.6 | 2.001 / 29.1 | element 4 |
| 7 | 32.8358 | 5.6712 | air |  |
| 8 | 44.709 | 1.3 | 1.7495 / 35 | element 5 |
| 9 | 27.641 | 5.8794 | 1.497 / 81.6 | element 6 |
| 10 | 253.4558 | 2 | air |  |
| 11 | 176.0529 | 1.05 | 1.62041 / 60.3 | element 7 |
| 12 | 42.8934 | 17.1921 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 41.4939 | 8.5455 | 1.7725 / 49.6 | element 8 |
| 15 | -31.117 | 1 | 1.74077 / 27.8 | element 9 |
| 16 | 20.9533 | 2.936 | air |  |
| 17 | 39.4873 | 3.1293 | 1.883 / 40.8 | element 10 |
| 18 | -123.8568 | 3.4283 | air |  |
| 19 | -53.3304 | 1.2 | 1.92286 / 20.9 | element 11 |
| 20 | 15.7977 | 9.5137 | 1.84666 / 23.8 | element 12 |
| 21 | -22.7716 | 0.8 | 1.8042 / 46.5 | element 13 |
| 22 | 42.748 | 7.2754 | air |  |
| 23 | -159.6171 | 3.6603 | 1.92286 / 20.9 | element 14 |
| 24 | -32.1256 | 6.4388 | air |  |
| 25 | -23.2987 | 4.8634 | 1.59349 / 67 | element 15 |
| 26 | -20.7332 | 39.4102 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 146.2049 | mm | 0.585 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.2181 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
