# Telephoto lens, 17 elements, 79.213 mm, f/1.65

- lens: US11841486B2/example-11
- source: US11841486B2
- example: Example 11, TABLE-US-00040 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 79.213
- f_number: 1.65
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 17 elements with spherical surfaces only. The focal length is 79.213 mm at f/1.65, with a half
field of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -386.94657 | 1.8 | 1.6968 / 55.53 | element 1 |
| 2 | 119.46581 | 2.5 | air |  |
| 3 | 207.26394 | 4 | 1.95375 / 32.32 | element 2 |
| 4 | -238.96341 | 0.1 | air |  |
| 5 | 76.64894 | 4.5 | 1.59522 / 67.73 | element 3 |
| 6 | 248.42469 | 0.1 | air |  |
| 7 | 63.92071 | 5.5 | 1.43875 / 94.66 | element 4 |
| 8 | 216.59149 | 0.1 | air |  |
| 9 | 107.16236 | 1.5 | 1.85025 / 30.05 | element 5 |
| 10 | 85.24799 | 7.998 | 1.65412 / 39.68 | element 6 |
| 11 | -205.11243 | 1 | air |  |
| 12 | -197.70982 | 1.5 | 1.92119 / 23.96 | element 7 |
| 13 | 90.62875 | 4.51 | 1.4586 / 90.19 | element 8 |
| 14 | -30275.61759 | 8.13 | air |  |
| 15 | infinity | 5.043 | air | stop |
| 16 | -43.4942 | 1 | 1.8919 / 37.13 | element 9 |
| 17 | 185.12129 | 6.01 | 1.7725 / 49.6 | element 10 |
| 18 | -44.59399 | 0.6 | air |  |
| 19 | -428.71303 | 4 | 2.1042 / 17.02 | element 11 |
| 20 | -76.0592 | 1.5 | 1.58144 / 40.75 | element 12 |
| 21 | 37.0098 | 14.864 | air |  |
| 22 | 36.00466 | 5.851 | 1.59522 / 67.73 | element 13 |
| 23 | -124.44012 | 0.1 | air |  |
| 24 | 829.97224 | 5.14 | 1.90043 / 37.37 | element 14 |
| 25 | -51.93826 | 1.36 | 1.6727 / 32.1 | element 15 |
| 26 | 28.1082 | 3.3 | air |  |
| 27 | 34.48127 | 9.174 | 1.7725 / 49.6 | element 16 |
| 28 | -110.39811 | 2.231 | air |  |
| 29 | -38.11168 | 1.35 | 1.48749 / 70.44 | element 17 |
| 30 | 89.57871 | 21.429 | air |  |
| 31 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 79.213 | mm | 0.317 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
