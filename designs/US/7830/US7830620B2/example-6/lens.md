# Camera lens, 6 elements, 5.83 mm, f/2

- lens: US7830620B2/example-6
- source: US7830620B2
- example: Example 6, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.83
- f_number: 2
- half_field_deg: 27.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 5.83 mm at f/2, with a half field of 27.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.77 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 5.46 | 1.95 | air |  |
| 3 | 15.37 | 2.5 | 1.788 / 47.4 | element 2 |
| 4 | -15.37 | 0.1 | air |  |
| 5 | 10.35 | 3 | 1.8348 / 42.7 | element 3 |
| 6 | -13.35 | 1.19 | air |  |
| 7 | infinity | 0.91 | air | stop |
| 8 | -6.07 | 1.01 | 1.9229 / 18.9 | element 4 |
| 9 | 8.97 | 0.57 | air |  |
| 10 | infinity | 2.5 | 1.8348 / 42.7 | element 5 |
| 11 | -5.99 | 0.1 | air |  |
| 12 | 9.68 | 2.3 | 1.5831 / 59.4 | element 6 |
| 13 | -22.71 | 3.69 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.83 | mm | 0.0233 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.69 | mm | 0.0455 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.11 | mm | 0.0809 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.41 | mm | 0.0593 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.17 | mm | 0.0574 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.96 | mm | 0.0957 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.15 | mm | 0.0206 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.1 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
