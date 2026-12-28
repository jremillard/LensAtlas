# Camera lens, 6 elements, 8.43 mm, f/1.8

- lens: US8355215B2/example-7
- source: US8355215B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.43
- f_number: 1.8
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 6 elements with spherical surfaces only. The focal length is 8.43 mm at f/1.8,
with a half field of 19.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.4988 | 1.8 | 1.58913 / 61.1 | element 1 |
| 2 | 3.8706 | 1.7493 | air |  |
| 3 | 8.7083 | 3.009 | 1.883 / 40.8 | element 2 |
| 4 | -17.9997 | 1.0642 | air |  |
| 5 | -11.9847 | 0.8156 | 1.92286 / 18.9 | element 3 |
| 6 | 17 | 0.2 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | infinity | 2.9205 | 1.883 / 40.8 | element 4 |
| 9 | -6.8698 | 0.15 | air |  |
| 10 | 22.9994 | 3.1001 | 1.883 / 40.8 | element 5 |
| 11 | -11.6623 | 1.1 | air |  |
| 12 | -6.9111 | 0.8014 | 1.92286 / 18.9 | element 6 |
| 13 | -49.9999 | 4.1743 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.43 | mm | 0.0337 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.1 | mm | 0.113 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.02 | mm | 0.0562 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.52 | mm | 0.0602 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.78 | mm | 0.0622 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.15 | mm | 0.0732 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.77 | mm | 0.0702 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
