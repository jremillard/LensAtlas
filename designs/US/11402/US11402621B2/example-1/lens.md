# Camera lens, 8 elements, 1 mm, f/4.99

- lens: US11402621B2/example-1
- source: US11402621B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.99
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and endoscope".
It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/4.99, with a half
field of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 21 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2092 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1673 | air |  |
| 3 | 2.1636 | 0.251 | 2.001 / 29.13 | element 1 |
| 4 | 0.7973 | 0.2677 | air |  |
| 5 | 12.6576 | 0.2845 | 2.001 / 29.13 | element 2 |
| 6 | 1.2868 | 0.1422 | air |  |
| 7 | infinity | 0.7613 | 2.001 / 29.13 | element 3 |
| 8 | -1.4574 | 0.753 | 1.5168 / 64.13 | element 4 |
| 9 | -1.2307 | 0.8366 | air |  |
| 10 | infinity | 0.0293 | air | stop |
| 11 | infinity | 1.2884 | 1.88299 / 40.78 | element 5 |
| 12 | 2.095 | 1.1044 | 1.51633 / 64.05 | element 6 |
| 13 | -1.4298 | 0.1088 | air |  |
| 14 | 2.1636 | 0.753 | 1.5168 / 64.2 | element 7 |
| 15 | -1.521 | 0.3849 | 2.00069 / 25.46 | element 8 |
| 16 | -4.594 | 0.3598 | air |  |
| 17 | infinity | 2.0916 | 1.5592 / 53.92 |  |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.66 | mm | 0.00664 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- Object 21 in front of the cover glass, the distance stated for the Table 1 data; the image lies on
  the back face of the last plate (printed distance 0.0000).
