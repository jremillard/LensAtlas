# Camera lens, 6 elements, 6.27 mm, f/2

- lens: US7830620B2/example-9
- source: US7830620B2
- example: Example 9, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.27
- f_number: 2
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 6.27 mm at f/2, with a half field of 25.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.53 | 0.7 | 1.755 / 52.3 | element 1 |
| 2 | 5.74 | 1.81 | air |  |
| 3 | 10.92 | 2.7 | 1.713 / 53.9 | element 2 |
| 4 | -15.65 | 0.1 | air |  |
| 5 | 9.96 | 3 | 1.8348 / 42.7 | element 3 |
| 6 | -16.96 | 1.17 | air |  |
| 7 | infinity | 0.91 | air | stop |
| 8 | -6.1 | 0.86 | 1.9229 / 18.9 | element 4 |
| 9 | 9.65 | 0.57 | air |  |
| 10 | -39.27 | 2.5 | 1.883 / 40.8 | element 5 |
| 11 | -6.23 | 0.1 | air |  |
| 12 | 9.26 | 2.4 | 1.6228 / 57.1 | element 6 |
| 13 | -24.98 | 3.7 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.27 | mm | 0.0251 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.05 | mm | 0.0484 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.42 | mm | 0.0754 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.92 | mm | 0.0634 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.95 | mm | 0.0316 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.1 | mm | 0.0648 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.15 | mm | 0.0892 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.16 | mm | 0.0206 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.2 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
