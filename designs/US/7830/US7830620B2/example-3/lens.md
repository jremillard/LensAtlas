# Camera lens, 6 elements, 5.07 mm, f/2

- lens: US7830620B2/example-3
- source: US7830620B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.07
- f_number: 2
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 5.07 mm at f/2, with a half field of 31.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.96 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 7.88 | 2.5 | air |  |
| 3 | -43.22 | 2.8 | 1.878 / 39.1 | element 2 |
| 4 | -10.39 | 3.01 | air |  |
| 5 | 6.47 | 4.5 | 1.755 / 52.3 | element 3 |
| 6 | -17.58 | 0.25 | air |  |
| 7 | infinity | 1.06 | air | stop |
| 8 | -5.17 | 0.7 | 1.9229 / 18.9 | element 4 |
| 9 | 8.65 | 0.57 | air |  |
| 10 | -42.76 | 2.5 | 1.8348 / 42.7 | element 5 |
| 11 | -5.41 | 0.1 | air |  |
| 12 | 7.16 | 1.53 | 1.75 / 52.8 | element 6 |
| 13 | 130.42 | 3.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.07 | mm | 0.0203 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.6 | mm | 0.0608 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.98 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.81 | mm | 0.0545 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.21 | mm | 0.0577 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.05 | mm | 0.0804 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.26 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.3 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
