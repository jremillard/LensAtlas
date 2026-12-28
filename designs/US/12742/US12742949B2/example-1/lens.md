# Telephoto lens, 20 elements, 485 mm, f/5.8

- lens: US12742949B2/example-1
- source: US12742949B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 485
- f_number: 5.8
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by SIGMA CORPORATION from the patent "Imaging optical system". It has 20 elements
with spherical surfaces only. The focal length is 485 mm at f/5.8, with a half field of 2.53
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.6213 | 8.5472 | 1.497 / 81.61 | element 1 |
| 2 | 1855.0184 | 0.2257 | air |  |
| 3 | 82.1712 | 9.8467 | 1.437 / 95.1 | element 2 |
| 4 | 291.1918 | 3.7 | air |  |
| 5 | 86.2308 | 2.5 | 1.7725 / 49.63 | element 3 |
| 6 | 57.9504 | 3.3543 | air |  |
| 7 | 61.4411 | 9.64 | 1.437 / 95.1 | element 4 |
| 8 | 197.3978 | 18.5622 | air |  |
| 9 | -333.8043 | 2 | 1.7725 / 49.63 | element 5 |
| 10 | 93.3984 | 0.3617 | air |  |
| 11 | 73.6505 | 9.0058 | 1.437 / 95.1 | element 6 |
| 12 | -256.0975 | 29.8177 | air |  |
| 13 | 126.7983 | 1.5 | 1.7725 / 49.63 | element 7 |
| 14 | 32.4202 | 6.7928 | 1.56732 / 42.84 | element 8 |
| 15 | 614.677 | 5.1467 | air |  |
| 16 | 91.765 | 2.6326 | 1.6727 / 32.17 | element 9 |
| 17 | 5455.7778 | 1.5 | 1.7725 / 49.63 | element 10 |
| 18 | 49.7976 | 28.9503 | air |  |
| 19 | infinity | 14.3265 | air | stop |
| 20 | 115.6881 | 3.1058 | 1.6727 / 32.17 | element 11 |
| 21 | -37.9788 | 1 | 1.59282 / 68.62 | element 12 |
| 22 | 70.0614 | 2.1219 | air |  |
| 23 | -243.6318 | 0.9 | 1.883 / 40.81 | element 13 |
| 24 | 47.2089 | 5.8618 | air |  |
| 25 | 28.0943 | 5.4009 | 1.6896 / 31.14 | element 14 |
| 26 | -1449.5194 | 5.0141 | air |  |
| 27 | -357.0678 | 1 | 1.94594 / 17.98 | element 15 |
| 28 | 21.1709 | 5.9068 | 1.69895 / 30.05 | element 16 |
| 29 | 149.0456 | 2.9324 | air |  |
| 30 | 41.7292 | 10.1981 | 1.7552 / 27.53 | element 17 |
| 31 | -22.5524 | 1 | 1.883 / 40.81 | element 18 |
| 32 | 31.9918 | 7.5209 | 1.77047 / 29.74 | element 19 |
| 33 | -92.9755 | 3.7907 | air |  |
| 34 | -34.1613 | 1 | 1.90043 / 37.37 | element 20 |
| 35 | -86.9114 | 37.168151 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 485 | mm | 1.94 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.1732 | mm | 0.242 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
