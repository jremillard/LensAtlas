# Wide-angle lens, 6 elements, 2.621 mm, f/2

- lens: US9581791B1/embodiment-5
- source: US9581791B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.621
- f_number: 2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical image
capturing system". It has 6 elements with spherical surfaces only. The focal length is 2.621 mm at
f/2, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.96636309 | 2 | 1.835 / 42.7 | element 1 |
| 2 | 5.653617366 | 5.119 | air |  |
| 3 | 25.92500341 | 1.017 | 1.835 / 42.7 | element 2 |
| 4 | 4.558423113 | 5 | air |  |
| 5 | 7.422119846 | 1.582 | 1.846 / 24.57 | element 3 |
| 6 | 252.7484919 | 3.468 | air |  |
| 7 | infinity | 0.523 | air | stop |
| 8 | 21.77183468 | 1.966 | 1.669 / 49.37 | element 4 |
| 9 | -2.957683742 | 0.5 | 1.847 / 23.8 | element 5 |
| 10 | -10.53741358 | 0.1 | air |  |
| 11 | 10.80776185 | 2.286 | 1.517 / 64.13 | element 6 |
| 12 | -13.99698006 | 3.955 | air |  |
| 13 | infinity | 1.5 | 1.517 / 64.13 |  |
| 14 | infinity | 1.043 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.621 | mm | 0.0105 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.998 | mm | 0.088 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.742 | mm | 0.0539 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.945 | mm | 0.0716 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.006 | mm | 0.032 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.969 | mm | 0.0398 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.145 | mm | 0.0972 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Image height 4 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
