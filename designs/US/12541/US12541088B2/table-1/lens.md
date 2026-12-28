# Camera lens, 7 elements, 1 mm, f/6.7

- lens: US12541088B2/table-1
- source: US12541088B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.7
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective optical system for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/6.7, with
a half field of 39.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2048 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1638 | air |  |
| 3 | 4.2709 | 0.2375 | 1.88299 / 40.78 | element 1 |
| 4 | 0.9212 | 0.2211 | air |  |
| 5 | infinity | 0.3907 | 2.001 / 29.13 |  |
| 6 | infinity | 0.0136 | air |  |
| 7 | infinity | 0.4916 | 2.001 / 29.13 |  |
| 8 | infinity | 0.6731 | 2.001 / 29.13 |  |
| 9 | infinity | 0.4918 | 2.001 / 29.13 |  |
| 10 | infinity | 0.0287 | air | stop |
| 11 | infinity | 0.516 | 2.0509 / 26.94 | element 2 |
| 12 | -3.3231 | 0.475 | air |  |
| 13 | -2.8708 | 0.6552 | 1.62299 / 58.16 | element 3 |
| 14 | -0.9212 | 0.303 | 1.88299 / 40.78 | element 4 |
| 15 | -1.5565 | 0.0819 | air |  |
| 16 | infinity | 0.5651 | 1.43875 / 94.66 | element 5 |
| 17 | -1.8988 | 0.0819 | air |  |
| 18 | 2.3406 | 0.647 | 1.694 / 56.29 | element 6 |
| 19 | -2.3406 | 0.2457 | 2.0509 / 26.94 | element 7 |
| 20 | 7.4399 | 0.823 | air |  |
| 21 | infinity | 1.5562 | 1.88299 / 40.78 |  |
| 22 | infinity | -0.026422 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.62 | mm | 0.00648 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
