# Camera lens, 16 elements, 55.5 mm, f/2

- lens: US8416502B2/example-1
- source: US8416502B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55.5
- f_number: 2
- half_field_deg: 13.42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 55.5 mm at f/2, with a half field of 13.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15. The drawing marks element 9, the lens with the smallest diameter, as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.4181 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 226.929 | 1.7 | 1.805 / 25.4 | element 1 |
| 2 | 123.949 | 12.04 | 1.5957 / 60.5 | element 2 |
| 3 | -353.548 | 0.5 | air |  |
| 4 | 59.378 | 10.67 | 1.497 / 81.5 | element 3 |
| 5 | 145 | 0.5 | air |  |
| 6 | 48.905 | 8.27 | 1.77354 / 49.4 | element 4 |
| 7 | 31.481 | 13.03 | air |  |
| 8 | 179.776 | 1.7 | 1.49814 / 64.1 | element 5 |
| 9 | 55.579 | 6.5 | air |  |
| 10 | -135 | 1.7 | 1.49346 / 66.3 | element 6 |
| 11 | 41.531 | 5.53 | 1.82958 / 34.8 | element 7 |
| 12 | 978.174 | 2.24 | air |  |
| 13 | -74.906 | 1.7 | 1.57171 / 42.3 | element 8 |
| 14 | 210.908 | 60.72 | air |  |
| 15 | -41.246 | 1.7 | 1.72416 / 37.1 | element 9, stop |
| 16 | 86.206 | 1.85 | air |  |
| 17 | -539.073 | 3.65 | 1.70795 / 54.5 | element 10 |
| 18 | -67.957 | 0.53 | air |  |
| 19 | 98.301 | 9 | 1.805 / 25.4 | element 11 |
| 20 | -88.981 | 15.27 | air |  |
| 21 | 69.107 | 12 | 1.497 / 81.5 | element 12 |
| 22 | -65.744 | 0.5 | air |  |
| 23 | 150.798 | 8.81 | 1.497 / 81.5 | element 13 |
| 24 | -43.038 | 4.62 | 1.72016 / 32.3 | element 14 |
| 25 | 48.078 | 3.57 | air |  |
| 26 | 246.574 | 4.64 | 1.487 / 70.2 | element 15 |
| 27 | -136.913 | 1.32 | air |  |
| 28 | 63.234 | 5.75 | 1.70232 / 55 | element 16 |
| 29 | 903.292 | 2.5 | air |  |
| 30 | infinity | 43 | 1.51633 / 64.1 |  |
| 31 | infinity | 5 | air |  |
| 32 | infinity | 23 | 1.80518 / 25.4 |  |
| 33 | infinity | 7.24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.5 | mm | 0.222 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
