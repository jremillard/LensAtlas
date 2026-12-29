# Camera lens, 6 elements, 8.82 mm, f/1.8

- lens: US8355215B2/example-5
- source: US8355215B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.82
- f_number: 1.8
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 6 elements with spherical surfaces only. The focal length is 8.82 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.4998 | 2 | 1.58913 / 61.1 | element 1 |
| 2 | 4.1128 | 2.2968 | air |  |
| 3 | 8.0308 | 3.0634 | 1.883 / 40.8 | element 2 |
| 4 | -16.6106 | 0.2578 | air |  |
| 5 | infinity | 0.7074 | air | stop |
| 6 | -10.0292 | 0.8 | 1.92286 / 18.9 | element 3 |
| 7 | 17 | 0.4 | air |  |
| 8 | infinity | 2.9 | 1.83598 / 45.5 | element 4 |
| 9 | -7.0107 | 0.15 | air |  |
| 10 | 23 | 3 | 1.83588 / 44.2 | element 5 |
| 11 | -12 | 1 | air |  |
| 12 | -6.0962 | 0.8 | 1.71764 / 29.4 | element 6 |
| 13 | -39.9997 | 4.1501 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.82 | mm | 0.0353 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.28 | mm | 0.13 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.51 | mm | 0.0521 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.74 | mm | 0.0539 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.39 | mm | 0.0671 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.82 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.12 | mm | 0.081 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
