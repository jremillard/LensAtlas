# Camera lens, 20 elements, 71.4 mm, f/4.1

- lens: US8441739B2/table-1
- source: US8441739B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 4.1
- half_field_deg: 17.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method of manufacturing zoom optical system". It has 20 elements with spherical surfaces only. The
focal length is 71.4 mm at f/4.1, with a half field of 17.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.107 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.5999 | 2.5 | 1.833378 / 33.17 | element 1 |
| 2 | 62.4829 | 8.8 | 1.49782 / 82.52 | element 2 |
| 3 | -3786.7547 | 0.1 | air |  |
| 4 | 62.192 | 8.5 | 1.49782 / 82.52 | element 3 |
| 5 | 2842.4167 | 1.5 | air |  |
| 6 | 2570.3752 | 2 | 1.824372 / 41.37 | element 4 |
| 7 | 33.8242 | 5.9498 | air |  |
| 8 | -74.3443 | 1.8 | 1.488625 / 71.58 | element 5 |
| 9 | 36.7151 | 4.7771 | 1.84666 / 23.78 | element 6 |
| 10 | -780.6979 | 2.6316 | air |  |
| 11 | -49.1692 | 1.8 | 1.729157 / 54.66 | element 7 |
| 12 | 487.4476 | 19.359 | air |  |
| 13 | 133.3716 | 3.4283 | 1.729157 / 54.66 | element 8 |
| 14 | -119.7323 | 0.1 | air |  |
| 15 | 146.3097 | 2 | 1.834 / 37.16 | element 9 |
| 16 | 42.6439 | 5.9 | 1.603001 / 65.46 | element 10 |
| 17 | -89.8556 | 13.065 | air |  |
| 18 | -50 | 2 | 1.761705 / 29.19 | element 11 |
| 19 | -69.7595 | 18.897 | air |  |
| 20 | infinity | 0 | air | stop |
| 21 | 52.0128 | 3.7289 | 1.716445 / 55.44 | element 12 |
| 22 | -358.6198 | 0.1 | air |  |
| 23 | 44.5918 | 4 | 1.49782 / 82.52 | element 13 |
| 24 | -375.0581 | 2 | 1.849814 / 30.97 | element 14 |
| 25 | 50.795 | 18.7122 | air |  |
| 26 | infinity | 2 | air |  |
| 27 | 69.5944 | 3.4 | 1.80809 / 22.79 | element 15 |
| 28 | -100.4799 | 1.6 | 1.657677 / 54.98 | element 16 |
| 29 | 34.2068 | 2.641 | air |  |
| 30 | -346.143 | 1.6 | 1.841009 / 30.09 | element 17 |
| 31 | 70.2413 | 3 | air |  |
| 32 | 55.6811 | 3.9 | 1.514739 / 64.49 | element 18 |
| 33 | -95.4983 | 0.1 | air |  |
| 34 | 59.3918 | 3.9 | 1.514062 / 64.62 | element 19 |
| 35 | -131.7941 | 4.9899 | air |  |
| 36 | -37.0818 | 1.9 | 1.800999 / 34.96 | element 20 |
| 37 | -73.3082 | 51.904223 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 51.9 | mm | 0.208 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.107 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
