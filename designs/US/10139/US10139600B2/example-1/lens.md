# Camera lens, 14 elements, 108.47 mm, f/2.06

- lens: US10139600B2/example-1
- source: US10139600B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 108.47
- f_number: 2.06
- half_field_deg: 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 108.47 mm at f/2.06, with a half field
of 14.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.0201 | 3.95 | 1.95375 / 32.32 | element 1 |
| 2 | 265.8358 | 0.1 | air |  |
| 3 | 106.1474 | 5.32 | 1.55032 / 75.5 | element 2 |
| 4 | -625.6445 | 0.36 | air |  |
| 5 | infinity | 1.73 | 1.56732 / 42.81 | element 3 |
| 6 | 49.383 | 5.98 | 1.883 / 39.22 | element 4 |
| 7 | 192.1886 | 1.49 | air |  |
| 8 | infinity | 1.7 | 1.6398 / 34.49 | element 5 |
| 9 | 30.778 | 10.1 | 1.55032 / 75.5 | element 6 |
| 10 | infinity | 6.01 | air |  |
| 11 | infinity | 4.7 | air | stop |
| 12 | -380.4254 | 3.07 | 1.95906 / 17.47 | element 7 |
| 13 | -70.629 | 1.22 | 1.8515 / 40.78 | element 8 |
| 14 | 51.2612 | 18.19 | air |  |
| 15 | -230.3817 | 5.18 | 1.55032 / 75.5 | element 9 |
| 16 | -39.23 | 1.63 | 1.68893 / 31.16 | element 10 |
| 17 | -102.2608 | 0.1 | air |  |
| 18 | 48.4494 | 8.75 | 1.59282 / 68.62 | element 11 |
| 19 | -82.654 | 1.8 | 1.76182 / 26.61 | element 12 |
| 20 | 82.654 | 9.96 | air |  |
| 21 | 119.8382 | 7.04 | 2.001 / 29.13 | element 13 |
| 22 | -96.6341 | 19.51 | air |  |
| 23 | -37.7586 | 1.47 | 1.5168 / 64.21 | element 14 |
| 24 | -163.9992 | 23.8566 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.0003 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108.47 | mm | 0.434 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.97 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
