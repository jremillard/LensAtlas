# Camera lens, 7 elements, 1 mm, f/5.5

- lens: US12541088B2/table-19
- source: US12541088B2
- example: Table 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.5
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective optical system for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.5, with
a half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2125 | 1.768 / 71.7 |  |
| 2 | infinity | 0.17 | air |  |
| 3 | 2.9313 | 0.272 | 1.90043 / 37.37 | element 1 |
| 4 | 0.8969 | 0.2465 | air |  |
| 5 | infinity | 0.4102 | 2.0509 / 26.94 |  |
| 6 | infinity | 0.0044 | air |  |
| 7 | infinity | 0.5216 | 2.0509 / 26.94 |  |
| 8 | infinity | 0.6992 | 2.0509 / 26.94 |  |
| 9 | infinity | 0.5101 | 2.0509 / 26.94 |  |
| 10 | infinity | 0.0298 | air | stop |
| 11 | infinity | 0.4846 | 2.00069 / 25.46 | element 2 |
| 12 | -3.3131 | 0.5186 | air |  |
| 13 | 1.6161 | 0.6376 | 1.5168 / 64.2 | element 3 |
| 14 | -1.6161 | 0.3231 | 1.673 / 38.26 | element 4 |
| 15 | 1.895 | 0.1615 | air |  |
| 16 | infinity | 0.7056 | 1.72916 / 54.68 | element 5 |
| 17 | -1.8091 | 0.085 | air |  |
| 18 | 2.5785 | 0.7566 | 1.772 / 49.98 | element 6 |
| 19 | -2.5785 | 0.2465 | 1.89286 / 20.36 | element 7 |
| 20 | infinity | 0.375 | air |  |
| 21 | infinity | 1.6153 | 2.001 / 29.13 |  |
| 22 | infinity | -0.025439 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.16 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.28703). The patent means something else, or the number was misread.
