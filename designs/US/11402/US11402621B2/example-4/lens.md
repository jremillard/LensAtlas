# Camera lens, 8 elements, 1 mm, f/5.01

- lens: US11402621B2/example-4
- source: US11402621B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.01
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and endoscope".
It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/5.01, with a half
field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 23 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2255 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1804 | air |  |
| 3 | 3.5508 | 0.2797 | 2.001 / 29.13 | element 1 |
| 4 | 1.1277 | 0.2526 | air |  |
| 5 | 5.1061 | 0.2797 | 2.001 / 29.13 | element 2 |
| 6 | 1.438 | 0.1534 | air |  |
| 7 | 90.2148 | 0.9924 | 2.0509 / 26.94 | element 3 |
| 8 | 9.0207 | 0.7397 | 2.001 / 29.13 | element 4 |
| 9 | -1.8043 | 0.7217 | air |  |
| 10 | infinity | 0.0316 | air | stop |
| 11 | infinity | 1.1728 | 1.88299 / 40.78 | element 5 |
| 12 | 1.6402 | 1.3532 | 1.5186 / 69.89 | element 6 |
| 13 | -1.3753 | 0.0902 | air |  |
| 14 | 4.5254 | 0.8841 | 1.62041 / 60.29 | element 7 |
| 15 | -1.2888 | 0.3067 | 2.00069 / 25.46 | element 8 |
| 16 | -2.8152 | 0.406 | air |  |
| 17 | infinity | 2.3005 | 1.5592 / 53.92 |  |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.85 | mm | 0.0074 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- Object 23 in front of the cover glass, the distance stated for the Table 7 data; the image lies on
  the back face of the last plate (printed distance 0.0000).
