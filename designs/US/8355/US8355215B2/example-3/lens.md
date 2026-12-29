# Camera lens, 6 elements, 8.76 mm, f/1.8

- lens: US8355215B2/example-3
- source: US8355215B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.76
- f_number: 1.8
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 6 elements with spherical surfaces only. The focal length is 8.76 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.499 | 1.8 | 1.58913 / 61.1 | element 1 |
| 2 | 4.2069 | 1.7998 | air |  |
| 3 | 7.5545 | 3.0042 | 1.883 / 40.8 | element 2 |
| 4 | -19.9847 | 0.2694 | air |  |
| 5 | infinity | 0.7086 | air | stop |
| 6 | -9.2005 | 0.8 | 1.92286 / 18.9 | element 3 |
| 7 | 14.2958 | 0.4 | air |  |
| 8 | infinity | 2.9 | 1.883 / 40.8 | element 4 |
| 9 | -6.8453 | 0.15 | air |  |
| 10 | 23.0023 | 3 | 1.883 / 40.8 | element 5 |
| 11 | -12.0003 | 1 | air |  |
| 12 | -7.1995 | 0.8 | 1.76182 / 26.5 | element 6 |
| 13 | -71.2875 | 4.2478 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.76 | mm | 0.035 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.74 | mm | 0.134 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.54 | mm | 0.0523 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.75 | mm | 0.062 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.31 | mm | 0.0745 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.57 | mm | 0.0846 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
