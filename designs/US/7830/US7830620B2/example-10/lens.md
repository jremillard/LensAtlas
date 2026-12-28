# Camera lens, 6 elements, 6.77 mm, f/2

- lens: US7830620B2/example-10
- source: US7830620B2
- example: Example 10, TABLE-US-00011 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.77
- f_number: 2
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 6.77 mm at f/2, with a half field of 23.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.54 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 5.94 | 1.84 | air |  |
| 3 | 13.84 | 2.5 | 1.788 / 47.4 | element 2 |
| 4 | -19.55 | 0.1 | air |  |
| 5 | 9.44 | 3 | 1.8348 / 42.7 | element 3 |
| 6 | -16.44 | 1.27 | air |  |
| 7 | infinity | 0.77 | air | stop |
| 8 | -7.45 | 1.07 | 1.9229 / 18.9 | element 4 |
| 9 | 8.72 | 0.57 | air |  |
| 10 | infinity | 2.5 | 1.883 / 40.8 | element 5 |
| 11 | -7 | 0.1 | air |  |
| 12 | 9.3 | 2.2 | 1.5831 / 59.4 | element 6 |
| 13 | -57.01 | 3.95 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.77 | mm | 0.0271 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.27 | mm | 0.0502 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.63 | mm | 0.085 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.58 | mm | 0.0606 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.22 | mm | 0.0338 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.93 | mm | 0.0634 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.88 | mm | 0.111 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.41 | mm | 0.0216 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.4 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
