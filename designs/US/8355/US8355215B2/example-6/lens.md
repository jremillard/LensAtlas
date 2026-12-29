# Camera lens, 6 elements, 8.87 mm, f/1.8

- lens: US8355215B2/example-6
- source: US8355215B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.87
- f_number: 1.8
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 6 elements with spherical surfaces only. The focal length is 8.87 mm at f/1.8.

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
| 1 | 8.4997 | 2 | 1.58913 / 61.1 | element 1 |
| 2 | 4.1863 | 2.1989 | air |  |
| 3 | 8.0259 | 3.0022 | 1.83481 / 42.7 | element 2 |
| 4 | -17.7358 | 0.2556 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -8.1279 | 0.8 | 1.92286 / 18.9 | element 3 |
| 7 | 26.4571 | 0.4003 | air |  |
| 8 | infinity | 2.9 | 1.834 / 37.2 | element 4 |
| 9 | -6.8778 | 0.15 | air |  |
| 10 | 15.9999 | 2.85 | 1.7725 / 49.6 | element 5 |
| 11 | -11.0362 | 1 | air |  |
| 12 | -6.1322 | 0.8 | 1.7552 / 27.5 | element 6 |
| 13 | -69.4406 | 4.4926 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.87 | mm | 0.0355 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.91 | mm | 0.135 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.99 | mm | 0.0559 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.25 | mm | 0.066 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.86 | mm | 0.0709 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.96 | mm | 0.0717 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
