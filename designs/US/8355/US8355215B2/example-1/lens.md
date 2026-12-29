# Camera lens, 6 elements, 8.46 mm, f/1.8

- lens: US8355215B2/example-1
- source: US8355215B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.46
- f_number: 1.8
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 6 elements with spherical surfaces only. The focal length is 8.46 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.6572 | 1.79 | 1.58913 / 61.1 | element 1 |
| 2 | 3.9432 | 1.67 | air |  |
| 3 | 8.7006 | 3.03 | 1.883 / 40.8 | element 2 |
| 4 | -18.0073 | 0.37 | air |  |
| 5 | infinity | 0.71 | air | stop |
| 6 | -11.5705 | 0.95 | 1.92286 / 18.9 | element 3 |
| 7 | 17.0984 | 0.4 | air |  |
| 8 | infinity | 2.9 | 1.883 / 40.8 | element 4 |
| 9 | -6.8482 | 0.15 | air |  |
| 10 | 22.978 | 3.1 | 1.883 / 40.8 | element 5 |
| 11 | -11.7631 | 1.08 | air |  |
| 12 | -7.1302 | 0.83 | 1.92286 / 18.9 | element 6 |
| 13 | -50.0658 | 4.1955 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.46 | mm | 0.0338 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.31 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.02 | mm | 0.0562 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.36 | mm | 0.0589 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.76 | mm | 0.0621 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.2 | mm | 0.0736 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.09 | mm | 0.0727 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
