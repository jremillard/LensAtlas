# Telephoto lens, 21 elements, 499.98 mm, f/5.79

- lens: US12742949B2/example-5
- source: US12742949B2
- example: Numerical Example 5, TABLE-US-00017 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 499.98
- f_number: 5.79
- half_field_deg: 2.46
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by SIGMA CORPORATION from the patent "Imaging optical system". It has 21 elements
with spherical surfaces only. The focal length is 499.98 mm at f/5.79, with a half field of 2.46
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.455 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.9553 | 7.2259 | 1.497 / 81.61 | element 1 |
| 2 | 1118.6991 | 5.9139 | air |  |
| 3 | 78.0278 | 12.7478 | 1.437 / 95.1 | element 2 |
| 4 | 454.9471 | 5.7283 | air |  |
| 5 | 82.0549 | 2.5 | 1.6968 / 55.46 | element 3 |
| 6 | 61.6396 | 30.2069 | air |  |
| 7 | 65.939 | 11.8209 | 1.437 / 95.1 | element 4 |
| 8 | -166.5051 | 2 | 1.7725 / 49.63 | element 5 |
| 9 | 82.4791 | 4.8154 | air |  |
| 10 | 45.3814 | 5.1733 | 1.437 / 95.1 | element 6 |
| 11 | 73.325 | 20.4403 | air |  |
| 12 | 93.6788 | 1.4 | 1.8707 / 40.73 | element 7 |
| 13 | 31.0049 | 9.1421 | 1.62004 / 36.3 | element 8 |
| 14 | 429.8293 | 17.0185 | air |  |
| 15 | 175.7816 | 0.9 | 1.497 / 81.61 | element 9 |
| 16 | 47.686 | 25.2166 | air |  |
| 17 | 46.7191 | 3.4927 | 1.437 / 95.1 | element 10 |
| 18 | 128.7495 | 2.7269 | air |  |
| 19 | infinity | 6.1727 | air | stop |
| 20 | -479.992 | 6.4679 | 1.437 / 95.1 | element 11 |
| 21 | -115.9436 | 1.122 | air |  |
| 22 | 67.7872 | 2.8066 | 1.72825 / 28.32 | element 12 |
| 23 | -60.9571 | 0.9 | 1.59282 / 68.62 | element 13 |
| 24 | 28.4378 | 4.3934 | air |  |
| 25 | -107.6193 | 0.9 | 1.8707 / 40.73 | element 14 |
| 26 | 42.1364 | 2.2 | air |  |
| 27 | 24.773 | 6.4089 | 1.73037 / 32.23 | element 15 |
| 28 | -60.2057 | 1.67 | air |  |
| 29 | -56.4289 | 1 | 1.94594 / 17.98 | element 16 |
| 30 | 18.0984 | 6.2978 | 1.6727 / 32.17 | element 17 |
| 31 | -213.9943 | 0.2 | air |  |
| 32 | 40.9517 | 8.1326 | 1.80809 / 22.76 | element 18 |
| 33 | -18.5101 | 1 | 1.883 / 40.81 | element 19 |
| 34 | 66.1994 | 4.4519 | 1.75211 / 25.05 | element 20 |
| 35 | -346.0767 | 3.003 | air |  |
| 36 | -37.306 | 1 | 1.90043 / 37.37 | element 21 |
| 37 | -123.7684 | 47.674586 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 499.98 | mm | 2 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 47.6862 | mm | 0.25 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
