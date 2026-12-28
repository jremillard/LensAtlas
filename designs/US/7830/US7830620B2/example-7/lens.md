# Camera lens, 6 elements, 5.89 mm, f/2

- lens: US7830620B2/example-7
- source: US7830620B2
- example: Example 7, TABLE-US-00008 in text.md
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
| 1 | -23.65 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 5.29 | 1.98 | air |  |
| 3 | 10.89 | 2.7 | 1.788 / 47.4 | element 2 |
| 4 | -15.39 | 0.1 | air |  |
| 5 | 11.35 | 3 | 1.8348 / 42.7 | element 3 |
| 6 | -14.35 | 0.85 | air |  |
| 7 | infinity | 0.93 | air | stop |
| 8 | -5.94 | 0.99 | 1.9229 / 18.9 | element 4 |
| 9 | 9.4 | 0.57 | air |  |
| 10 | infinity | 2.5 | 1.883 / 40.8 | element 5 |
| 11 | -6.28 | 0.1 | air |  |
| 12 | 9.57 | 2.4 | 1.5831 / 59.4 | element 6 |
| 13 | -33.95 | 3.69 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.89 | mm | 0.0236 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.54 | mm | 0.0443 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.47 | mm | 0.0678 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.02 | mm | 0.0642 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.12 | mm | 0.057 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.07 | mm | 0.105 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.16 | mm | 0.0206 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.1 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
