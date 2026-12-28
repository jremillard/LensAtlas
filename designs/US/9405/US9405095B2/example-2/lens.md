# Camera lens, 9 elements, 100 mm, f/1.9

- lens: US9405095B2/example-2
- source: US9405095B2
- example: Example 2, TABLE-US-00003 in text.md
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
| 1 | 106.14408 | 10.9 | 1.7725 / 49.6 | element 1 |
| 2 | 1296.19109 | 8.489 | air |  |
| 3 | 48.35243 | 9.998 | 1.80518 / 25.42 | element 2 |
| 4 | 56.9554 | 0.267 | air |  |
| 5 | 56.77243 | 7.04 | 1.618 / 63.33 | element 3 |
| 6 | 93.37192 | 3.349 | air |  |
| 7 | 163.36512 | 2.526 | 1.84666 / 23.78 | element 4 |
| 8 | 30.94222 | 20.581 | air |  |
| 9 | infinity | 13.67 | air | stop |
| 10 | -26.13455 | 2.098 | 1.62004 / 36.26 | element 5 |
| 11 | -231.89447 | 9.656 | 1.618 / 63.33 | element 6 |
| 12 | -32.00752 | 0.267 | air |  |
| 13 | 230.31263 | 5.674 | 1.834 / 37.16 | element 7 |
| 14 | -97.65407 | 1.98 | air |  |
| 15 | 196.10293 | 9.977 | 1.497 / 81.54 | element 8 |
| 16 | -120.41841 | 2.234 | 1.8061 / 33.27 | element 9 |
| 17 | -318.64193 | 2.009 | air |  |
| 18 | infinity | 2.009 | 1.90682 / 21.2 |  |
| 19 | infinity | 4.017 | air |  |
| 20 | infinity | 3.08 | 1.5168 / 64.2 |  |
| 21 | infinity | 48.916 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
