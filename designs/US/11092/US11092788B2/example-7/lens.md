# Camera lens, 11 elements, 16.127 mm, f/1.84

- lens: US11092788B2/example-7
- source: US11092788B2
- example: Example 7, TABLE-US-00020 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.127
- f_number: 1.84
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 16.127 mm at f/1.84, with a half field
of 30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.97293 | 1 | 2.001 / 29.13 | element 1 |
| 2 | 14.02973 | 3.905 | air |  |
| 3 | -148.00786 | 1 | 1.92286 / 18.9 | element 2 |
| 4 | 24.08655 | 2.651 | air |  |
| 5 | -68.5957 | 1 | 1.90366 / 31.31 | element 3 |
| 6 | 44.52832 | 4.479 | 1.95906 / 17.47 | element 4 |
| 7 | -51.91903 | 0.2 | air |  |
| 8 | 30.32147 | 4.5 | 1.883 / 40.76 | element 5 |
| 9 | -42.27466 | 12.499 | air |  |
| 10 | infinity | 5.505 | air |  |
| 11 | -11.38487 | 1 | 1.7552 / 27.51 | element 6, stop |
| 12 | -312.6968 | 1.122 | air |  |
| 13 | -29.29837 | 3 | 1.755 / 52.32 | element 7 |
| 14 | -17.66877 | 0.5 | air |  |
| 15 | 327.34593 | 3.975 | 1.71299 / 53.87 | element 8 |
| 16 | -20.35729 | 0.2 | air |  |
| 17 | 65.83732 | 0.8 | 1.90525 / 35.04 | element 9 |
| 18 | 20.26902 | 4.96 | 1.497 / 81.54 | element 10 |
| 19 | -57.19295 | 0.3 | air |  |
| 20 | 27.01366 | 3 | 1.6968 / 55.53 | element 11 |
| 21 | 120.28671 | 10 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 11.571 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.127 | mm | 0.0645 | printed | TABLE-US-00020 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.23 | mm | 0.0889 | printed | TABLE-US-00020 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.5 deg | 9.2 | mm | 0.184 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
