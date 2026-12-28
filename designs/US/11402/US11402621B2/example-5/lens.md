# Camera lens, 7 elements, 1 mm, f/5

- lens: US11402621B2/example-5
- source: US11402621B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and endoscope".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5, with a half field
of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 23 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2259 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1807 | air |  |
| 3 | 2.337 | 0.2802 | 2.001 / 29.13 | element 1 |
| 4 | 0.9534 | 0.3207 | air |  |
| 5 | 11.7999 | 0.2711 | 2.001 / 29.13 | element 2 |
| 6 | 1.718 | 0.1356 | air |  |
| 7 | infinity | 1.0754 | 1.90265 / 35.72 | element 3 |
| 8 | -1.1297 | 1.0031 | 1.5186 / 69.89 | element 4 |
| 9 | -3.6682 | 0.6145 | air |  |
| 10 | infinity | 0.0316 | air | stop |
| 11 | infinity | 2.7383 | 1.43875 / 94.66 | element 5 |
| 12 | -1.718 | 0.1807 | air |  |
| 13 | 2.6551 | 0.8856 | 1.62041 / 60.29 | element 6 |
| 14 | -1.643 | 0.3253 | 2.00069 / 25.46 | element 7 |
| 15 | -5.9447 | 0.4699 | air |  |
| 16 | infinity | 2.2141 | 1.5592 / 53.92 |  |
| 17 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.86 | mm | 0.00744 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- Object 23 in front of the cover glass, the distance stated for the Table 9 data; the image lies on
  the back face of the last plate (printed distance 0.0000).
