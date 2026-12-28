# Camera lens, 6 elements, 8.86 mm, f/1.8

- lens: US8355215B2/example-8
- source: US8355215B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.86
- f_number: 1.8
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 6 elements with spherical surfaces only. The focal length is 8.86 mm at f/1.8,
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
| 1 | 8.4973 | 2.0033 | 1.58913 / 61.1 | element 1 |
| 2 | 4.2136 | 2.2154 | air |  |
| 3 | 7.9815 | 3.0096 | 1.883 / 40.8 | element 2 |
| 4 | -19.8735 | 0.9631 | air |  |
| 5 | -9.2018 | 0.8 | 1.92286 / 18.9 | element 3 |
| 6 | 15.6716 | 0.4 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | 2.9 | 1.883 / 40.8 | element 4 |
| 9 | -7.0728 | 0.15 | air |  |
| 10 | 22.9998 | 3 | 1.883 / 40.8 | element 5 |
| 11 | -12.0003 | 1 | air |  |
| 12 | -7.0686 | 0.8 | 1.76182 / 26.5 | element 6 |
| 13 | -59.9968 | 4.5488 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.86 | mm | 0.0354 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.16 | mm | 0.137 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.79 | mm | 0.0543 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.19 | mm | 0.0495 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.01 | mm | 0.0641 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.3 | mm | 0.0744 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.59 | mm | 0.0847 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
