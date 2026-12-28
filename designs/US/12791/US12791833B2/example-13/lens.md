# Camera lens, 11 elements, 8.22 mm, f/5.6

- lens: US12791833B2/example-13
- source: US12791833B2
- example: Example 13, TABLE-US-00028 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.22
- f_number: 5.6
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 8.22 mm at f/5.6, with a half field of
35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4112 | 1.6644 | 1.89286 / 20.36 | element 1 |
| 2 | 5.6664 | 2.042 | air |  |
| 3 | 33.4153 | 0.9999 | 1.90366 / 31.34 | element 2 |
| 4 | 8.3568 | 1.2281 | air |  |
| 5 | -51.5641 | 1.745 | 1.618 / 63.32 | element 3 |
| 6 | 6.8569 | 4.0666 | 1.804 / 46.53 | element 4 |
| 7 | -14.6457 | 1.2485 | air |  |
| 8 | 9.9604 | 0.9998 | 1.497 / 81.54 | element 5 |
| 9 | 4.1088 | 0.8001 | air |  |
| 10 | 6.7383 | 3.69 | 1.71736 / 29.52 | element 6 |
| 11 | 9.3501 | 0.7297 | air |  |
| 12 | infinity | 0.4998 | air | stop |
| 13 | infinity | 2.478 | 1.755 / 52.32 | element 7 |
| 14 | -6.7509 | 2.3537 | air |  |
| 15 | infinity | 0.9998 | 1.80518 / 25.42 | element 8 |
| 16 | 9.7538 | 0.7998 | air |  |
| 17 | 12.8123 | 4.349 | 1.497 / 81.54 | element 9 |
| 18 | -7.0746 | 0.7498 | 1.80518 / 25.42 | element 10 |
| 19 | -11.2523 | 2.1126 | air |  |
| 20 | infinity | 2.4107 | 1.62041 / 60.29 | element 11 |
| 21 | -22.6096 | 4 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 2 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.3786 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.22 | mm | 0.0329 | printed | TABLE-US-00028 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.37 | mm | 0.0295 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
