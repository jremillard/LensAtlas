# Camera lens, 7 elements, 1 mm, f/4.98

- lens: US11402621B2/example-7
- source: US11402621B2
- example: Example 7, TABLE-US-00013 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.98
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and endoscope".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/4.98, with a half
field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 26 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2593 | 1.768 / 71.7 |  |
| 2 | infinity | 0.2074 | air |  |
| 3 | 3.3095 | 0.3111 | 2.001 / 29.13 | element 1 |
| 4 | 1.06 | 0.3319 | air |  |
| 5 | 9.9078 | 0.3111 | 2.001 / 29.13 | element 2 |
| 6 | 2.5337 | 0.1348 | air |  |
| 7 | infinity | 1.1409 | 2.001 / 29.13 | element 3 |
| 8 | -1.2964 | 1.2239 | 1.58144 / 40.75 | element 4 |
| 9 | -10.4357 | 0.4563 | air |  |
| 10 | infinity | 0.0363 | air | stop |
| 11 | infinity | 3.1114 | 1.58913 / 61.13 | element 5 |
| 12 | -2.1199 | 0.1037 | air |  |
| 13 | 2.9662 | 0.8401 | 1.5186 / 69.89 | element 6 |
| 14 | -1.7227 | 0.4978 | 1.92286 / 20.88 | element 7 |
| 15 | -3.7047 | 0.4024 | air |  |
| 16 | infinity | 2.541 | 1.5592 / 53.92 |  |
| 17 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- Object 26 in front of the cover glass, the distance stated for the Table 13 data; the image lies
  on the back face of the last plate (printed distance 0.0000).
