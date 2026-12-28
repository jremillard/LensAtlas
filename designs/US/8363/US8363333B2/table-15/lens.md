# Camera lens, 13 elements, 59.56 mm, f/2.9

- lens: US8363333B2/table-15
- source: US8363333B2
- example: Table 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.56
- f_number: 2.9
- half_field_deg: 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 13
elements and one aspheric surface. The focal length is 59.56 mm at f/2.9, with a half field of 19.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.206 | 1.9 | 1.83481 / 42.7 | element 1 |
| 2 | 22.239 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 22.667 | 5.515 | air | asphere |
| 4 | 77.666 | 4.295 | 1.72916 / 54.7 | element 3 |
| 5 | -89.706 | 0.5 | air |  |
| 6 | 38.075 | 3.27 | 1.60311 / 60.7 | element 4 |
| 7 | 94.651 | 2.74 | air |  |
| 8 | 1039.216 | 1.2 | 1.58913 / 61.2 | element 5 |
| 9 | 25.436 | 5.15 | air |  |
| 10 | -29.797 | 1.7 | 1.70154 / 41.2 | element 6 |
| 11 | 25.978 | 8.59 | 1.83481 / 42.7 | element 7 |
| 12 | -30.192 | 11.62 | air |  |
| 13 | infinity | 17.965 | air | stop |
| 14 | 119.639 | 3.433 | 1.497 / 81.6 | element 8 |
| 15 | -42.524 | 0.1 | air |  |
| 16 | 40.6 | 4.626 | 1.58913 / 61.2 | element 9 |
| 17 | -40.743 | 2.491 | 1.84666 / 23.8 | element 10 |
| 18 | -385.713 | 1.7 | air |  |
| 19 | 213.039 | 1.3 | 1.72342 / 38 | element 11 |
| 20 | 25.057 | 2.576 | air |  |
| 21 | 2489.843 | 1.3 | 1.60311 / 60.7 | element 12 |
| 22 | 41.33 | 0.844 | air |  |
| 23 | 35.297 | 3.587 | 1.80518 / 25.5 | element 13 |
| 24 | 259.291 | 39.712997 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.098E-07 | 1.105E-08 | -5.748E-11 | 1.008E-13 | 5.344E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.56 | mm | 0.238 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.72 | mm | 0.159 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.8 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
