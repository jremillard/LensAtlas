# Camera lens, 6 elements, 8.9 mm, f/1.8

- lens: US8355215B2/example-10
- source: US8355215B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.9
- f_number: 1.8
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 6 elements with spherical surfaces only. The focal length is 8.9 mm at f/1.8,
with a half field of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.0494 | 2 | 1.5168 / 64.2 | element 1 |
| 2 | 4.2796 | 2.2967 | air |  |
| 3 | 7.8283 | 3.062 | 1.883 / 40.8 | element 2 |
| 4 | -21.9342 | 0.9659 | air |  |
| 5 | -8.9071 | 0.8 | 1.92286 / 18.9 | element 3 |
| 6 | 17.0337 | 0.3 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | infinity | 2.9002 | 1.883 / 40.8 | element 4 |
| 9 | -6.887 | 0.15 | air |  |
| 10 | 11.2181 | 3 | 1.58913 / 61.1 | element 5 |
| 11 | -11.2181 | 1 | air |  |
| 12 | -6.2497 | 0.8 | 1.7552 / 27.5 | element 6 |
| 13 | -50 | 4.2267 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.9 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.36 | mm | 0.131 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.86 | mm | 0.0549 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.25 | mm | 0.05 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.8 | mm | 0.0624 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.02 | mm | 0.0802 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.53 | mm | 0.0762 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
