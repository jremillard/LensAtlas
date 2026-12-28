# Camera lens, 11 elements, 6.27 mm, f/5.6

- lens: US12791833B2/example-1
- source: US12791833B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.27
- f_number: 5.6
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 6.27 mm at f/5.6, with a half field of
36.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8495 | 0.9998 | 1.84666 / 23.78 | element 1 |
| 2 | 4.6897 | 1.0832 | air |  |
| 3 | 11.2206 | 0.9998 | 1.83481 / 42.74 | element 2 |
| 4 | 5.4071 | 1.1273 | air |  |
| 5 | -36.554 | 1.0098 | 1.497 / 81.54 | element 3 |
| 6 | 5.424 | 2.9602 | 1.8919 / 37.13 | element 4 |
| 7 | -15.3513 | 0.0998 | air |  |
| 8 | 26.2012 | 0.9998 | 1.8044 / 39.58 | element 5 |
| 9 | 3.7356 | 0.3369 | air |  |
| 10 | 7.6924 | 1.8038 | 1.89286 / 20.36 | element 6 |
| 11 | infinity | 1.2935 | air |  |
| 12 | infinity | 0.0998 | air | stop |
| 13 | 16.6504 | 2.2359 | 1.7725 / 49.6 | element 7 |
| 14 | -5.6626 | 1.055 | air |  |
| 15 | -14.457 | 0.9999 | 1.89286 / 20.36 | element 8 |
| 16 | 7.1738 | 0.2369 | air |  |
| 17 | 16.3518 | 4.4954 | 1.497 / 81.54 | element 9 |
| 18 | -3.9283 | 0.7498 | 1.89286 / 20.36 | element 10 |
| 19 | -5.8624 | 2.2519 | air |  |
| 20 | 20.6611 | 2.2314 | 1.95906 / 17.47 | element 11 |
| 21 | -63.2423 | 1 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 4.8742 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.27 | mm | 0.0251 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.53 | mm | 0.0261 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
