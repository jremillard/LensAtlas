# Camera lens, 12 elements, 8.22 mm, f/5.6

- lens: US12791833B2/example-10
- source: US12791833B2
- example: Example 10, TABLE-US-00022 in text.md
- type: camera lens
- elements: 12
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
12 elements with spherical surfaces only. The focal length is 8.22 mm at f/5.6, with a half field of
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
| 1 | 8.672 | 1.0075 | 1.85478 / 24.8 | element 1 |
| 2 | 4.9567 | 1.1703 | air |  |
| 3 | 12.2517 | 1.0002 | 1.8515 / 40.78 | element 2 |
| 4 | 5.2603 | 1.4075 | air |  |
| 5 | -20.3539 | 1.0101 | 1.53172 / 48.84 | element 3 |
| 6 | 5.7458 | 3.5082 | 1.8919 / 37.13 | element 4 |
| 7 | -12.5565 | 0.0998 | air |  |
| 8 | 14.3596 | 0.9998 | 1.56732 / 42.82 | element 5 |
| 9 | 3.9194 | 0.2482 | air |  |
| 10 | 5.6596 | 1.8957 | 1.95375 / 32.32 | element 6 |
| 11 | 12.1285 | 1.2072 | air |  |
| 12 | infinity | 0.4998 | air | stop |
| 13 | 30.6099 | 2.3132 | 1.755 / 52.32 | element 7 |
| 14 | -7.168 | 0.1 | air |  |
| 15 | infinity | 1.0001 | 1.80518 / 25.42 | element 8 |
| 16 | 7.3768 | 2.668 | air |  |
| 17 | 12.3007 | 5.4697 | 1.43875 / 94.66 | element 9 |
| 18 | -5.6242 | 0.7498 | 1.94595 / 17.98 | element 10 |
| 19 | -9.1013 | 0.0998 | air |  |
| 20 | -19.7792 | 0.7498 | 1.94595 / 17.98 | element 11 |
| 21 | -33.4034 | 0.8956 | air |  |
| 22 | 25.7206 | 2.8218 | 1.94595 / 17.98 | element 12 |
| 23 | -36.0906 | 0 | air |  |
| 24 | infinity | 2 | 1.51633 / 64.14 |  |
| 25 | infinity | 3.8526 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.22 | mm | 0.0329 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.17 | mm | 0.0207 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
