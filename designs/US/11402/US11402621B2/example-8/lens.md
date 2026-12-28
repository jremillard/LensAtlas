# Camera lens, 7 elements, 1 mm, f/4.99

- lens: US11402621B2/example-8
- source: US11402621B2
- example: Example 8, TABLE-US-00015 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.99
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and endoscope".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/4.99, with a half
field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 22 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2244 | 1.765 / 10 |  |
| 2 | infinity | 0.1795 | air |  |
| 3 | 4.9371 | 0.2783 | 2.001 / 29.13 | element 1 |
| 4 | 1.122 | 0.3142 | air |  |
| 5 | 4.5071 | 0.3591 | 2.0509 / 26.94 | element 2 |
| 6 | 1.7988 | 0.1356 | air |  |
| 7 | infinity | 1.167 | 1.90265 / 35.72 | element 3 |
| 8 | -1.122 | 1.0862 | 1.5186 / 69.89 | element 4 |
| 9 | -4.7381 | 0.7609 | air |  |
| 10 | infinity | 0.0314 | air | stop |
| 11 | infinity | 2.6032 | 1.43875 / 94.66 | element 5 |
| 12 | -2.0122 | 0.2693 | air |  |
| 13 | 2.6006 | 0.3321 | 2.00069 / 25.46 | element 6 |
| 14 | 1.2823 | 0.8887 | 1.62041 / 60.29 | element 7 |
| 15 | -5.1132 | 0.5932 | air |  |
| 16 | infinity | 2.1992 | 1.5592 / 53.92 |  |
| 17 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- Object 22 in front of the cover glass, the distance stated for the Table 15 data; the image lies
  on the back face of the last plate (printed distance 0.0000).
