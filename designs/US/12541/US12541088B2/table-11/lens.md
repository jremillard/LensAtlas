# Camera lens, 7 elements, 1 mm, f/5.49

- lens: US12541088B2/table-11
- source: US12541088B2
- example: Table 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.49
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective optical system for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.49, with
a half field of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2096 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1677 | air |  |
| 3 | 3.3566 | 0.2348 | 1.90043 / 37.37 | element 1 |
| 4 | 0.8846 | 0.2348 | air |  |
| 5 | infinity | 0.4 | 2.001 / 29.13 |  |
| 6 | infinity | 0.0139 | air |  |
| 7 | infinity | 0.5041 | 2.001 / 29.13 |  |
| 8 | infinity | 0.6886 | 2.001 / 29.13 |  |
| 9 | infinity | 0.5031 | 2.001 / 29.13 |  |
| 10 | infinity | 0.0293 | air | stop |
| 11 | infinity | 0.4863 | 2.1042 / 17.02 | element 2 |
| 12 | -3.3566 | 0.4807 | air |  |
| 13 | 2.2523 | 0.7044 | 1.6968 / 55.53 | element 3 |
| 14 | -2.8912 | 0.2935 | 1.92286 / 20.88 | element 4 |
| 15 | 1.8691 | 0.1174 | air |  |
| 16 | 4.0425 | 0.6457 | 1.95375 / 32.32 | element 5 |
| 17 | -2.1684 | 0.0839 | air |  |
| 18 | infinity | 0.26 | 1.69895 / 30.13 | element 6 |
| 19 | 1.5244 | 0.8385 | 1.804 / 46.53 | element 7 |
| 20 | -14.5231 | 0.4074 | air |  |
| 21 | infinity | 1.5932 | 2.001 / 29.13 |  |
| 22 | infinity | -0.02584 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.18 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
