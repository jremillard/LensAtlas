# Camera lens, 6 elements, 5.89 mm, f/2

- lens: US7830620B2/example-12
- source: US7830620B2
- example: Example 12, TABLE-US-00013 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.89
- f_number: 2
- half_field_deg: 27.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 5.89 mm at f/2, with a half field of 27.1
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
| 1 | -23.55 | 0.7 | 1.755 / 52.3 | element 1 |
| 2 | 5.13 | 1.85 | air |  |
| 3 | 10.25 | 2.7 | 1.804 / 46.6 | element 2 |
| 4 | -13.94 | 0.1 | air |  |
| 5 | 9.05 | 3 | 1.8348 / 42.7 | element 3 |
| 6 | -16.05 | 0.53 | air |  |
| 7 | infinity | 0.83 | air | stop |
| 8 | -6.73 | 0.72 | 2.1435 / 17.8 | element 4 |
| 9 | 9.61 | 0.57 | air |  |
| 10 | -23.93 | 2.5 | 1.883 / 40.8 | element 5 |
| 11 | -5.8 | 0.1 | air |  |
| 12 | 9.38 | 2.4 | 1.713 / 53.9 | element 6 |
| 13 | -31.95 | 3.69 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.89 | mm | 0.0236 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.73 | mm | 0.0618 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.33 | mm | 0.0586 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.38 | mm | 0.027 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.15 | mm | 0.0652 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.42 | mm | 0.0834 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.16 | mm | 0.0206 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.1 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
