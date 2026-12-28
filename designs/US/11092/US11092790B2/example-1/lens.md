# Camera lens, 8 elements, 24.267 mm, f/1.85

- lens: US11092790B2/example-1
- source: US11092790B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.267
- f_number: 1.85
- half_field_deg: 21.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 24.267 mm at f/1.85, with a half field of
21.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.20967 | 0.99 | 1.713 / 53.87 | element 1 |
| 2 | 21.78713 | 2.68 | air |  |
| 3 | infinity | 3.57 | 1.84667 / 23.79 | element 2 |
| 4 | -47.87325 | 6.2 | air |  |
| 5 | 16.78523 | 5.1 | 1.80401 / 46.57 | element 3 |
| 6 | -30.357 | 1.75 | 1.61293 / 37.01 | element 4 |
| 7 | 15.55703 | 5.08 | air |  |
| 8 | infinity | 6.2 | air | stop |
| 9 | -10.42256 | 2.57 | 1.84667 / 23.79 | element 5 |
| 10 | 65.348 | 4.28 | 1.58913 / 61.25 | element 6 |
| 11 | -14.60676 | 0.19 | air |  |
| 12 | infinity | 7.2 | 1.85151 / 40.73 | element 7 |
| 13 | -32.27998 | 0.23 | air |  |
| 14 | 53.50733 | 8 | 1.85151 / 40.73 | element 8 |
| 15 | -100.00663 | 10 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | 12.151 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.267 | mm | 0.0971 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.81 | mm | 0.0912 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.3 deg | 9.2 | mm | 0.184 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
