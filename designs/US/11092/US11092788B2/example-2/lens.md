# Camera lens, 11 elements, 12.371 mm, f/1.85

- lens: US11092788B2/example-2
- source: US11092788B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.371
- f_number: 1.85
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 12.371 mm at f/1.85, with a half field
of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.41445 | 2.42 | 2.001 / 29.13 | element 1 |
| 2 | 10.76445 | 5.34 | air |  |
| 3 | infinity | 1.17 | 1.6228 / 56.91 | element 2 |
| 4 | 16.39544 | 4.23 | air |  |
| 5 | infinity | 6.22 | 1.72825 / 28.31 | element 3 |
| 6 | -26.19033 | 0.2 | air |  |
| 7 | 42.58435 | 3.82 | 1.92287 / 18.9 | element 4 |
| 8 | infinity | 1.35 | air |  |
| 9 | -35.83706 | 1.91 | 1.90366 / 31.42 | element 5 |
| 10 | 33.35 | 4.73 | 1.713 / 53.87 | element 6 |
| 11 | -17.36773 | 6.6 | air |  |
| 12 | infinity | 4.75 | air | stop |
| 13 | -14.93706 | 1.23 | 1.84667 / 23.79 | element 7 |
| 14 | infinity | 0.5 | air |  |
| 15 | -52.58636 | 4.41 | 1.83481 / 42.73 | element 8 |
| 16 | -19.12775 | 1.91 | air |  |
| 17 | 87.44098 | 1.08 | 1.84667 / 23.79 | element 9 |
| 18 | 27.167 | 5.08 | 1.497 / 81.59 | element 10 |
| 19 | -27.167 | 0.36 | air |  |
| 20 | 42.67084 | 3.78 | 1.85151 / 40.73 | element 11 |
| 21 | -88.73563 | 10 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 11.26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.371 | mm | 0.0495 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.919 | mm | 0.0877 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.5 deg | 9.2 | mm | 0.184 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
