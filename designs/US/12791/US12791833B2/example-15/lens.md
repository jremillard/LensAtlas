# Camera lens, 11 elements, 8.23 mm, f/5.61

- lens: US12791833B2/example-15
- source: US12791833B2
- example: Example 15, TABLE-US-00032 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.23
- f_number: 5.61
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 8.23 mm at f/5.61, with a half field
of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.3026 | 1.0001 | 1.80809 / 22.76 | element 1 |
| 2 | 5.9103 | 1.6293 | air |  |
| 3 | 26.429 | 0.9998 | 1.79952 / 42.24 | element 2 |
| 4 | 9.4461 | 1.4202 | air |  |
| 5 | infinity | 1.0098 | 1.618 / 63.32 | element 3 |
| 6 | 6.9299 | 3.6557 | 1.834 / 37.17 | element 4 |
| 7 | -13.6738 | 0.0998 | air |  |
| 8 | 7.2597 | 1.4739 | 1.52841 / 76.45 | element 5 |
| 9 | 3.3522 | 0.9424 | air |  |
| 10 | 5.8766 | 1.7905 | 1.834 / 37.17 | element 6 |
| 11 | 7.7497 | 1.1185 | air |  |
| 12 | infinity | 0.4998 | air | stop |
| 13 | infinity | 2.6295 | 1.6993 / 51.11 | element 7 |
| 14 | -5.8734 | 0.0998 | air |  |
| 15 | 33.6713 | 0.9998 | 1.80809 / 22.76 | element 8 |
| 16 | 7.9332 | 2.4041 | air |  |
| 17 | 16.1563 | 4.2077 | 1.497 / 81.54 | element 9 |
| 18 | -6.7304 | 0.7498 | 1.85478 / 24.8 | element 10 |
| 19 | -12.015 | 1.9916 | air |  |
| 20 | infinity | 2.355 | 1.6727 / 32.1 | element 11 |
| 21 | -23.6162 | 4 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 2 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.3589 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.23 | mm | 0.0329 | printed | TABLE-US-00032 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.35 | mm | 0.0294 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
