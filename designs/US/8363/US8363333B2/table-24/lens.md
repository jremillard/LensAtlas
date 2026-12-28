# Camera lens, 13 elements, 91.86 mm, f/2.9

- lens: US8363333B2/table-24
- source: US8363333B2
- example: Table 24, TABLE-US-00024 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 91.86
- f_number: 2.9
- half_field_deg: 20.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 13
elements and one aspheric surface. The focal length is 91.86 mm at f/2.9, with a half field of 20.6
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
- Half field: 20.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.345 | 2.8 | 1.7859 / 43.9 | element 1 |
| 2 | 32.682 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 31.959 | 14.964 | air | asphere |
| 4 | 235.757 | 4.74 | 1.72916 / 54.7 | element 3 |
| 5 | -172.841 | 0.5 | air |  |
| 6 | 64.16 | 5.58 | 1.60311 / 60.7 | element 4 |
| 7 | 721.891 | 3.8 | air |  |
| 8 | -8034.427 | 1.8 | 1.56384 / 60.8 | element 5 |
| 9 | 40.294 | 10.761 | air |  |
| 10 | -47.886 | 2.5 | 1.70154 / 41.2 | element 6 |
| 11 | 45.43 | 12.442 | 1.83481 / 42.7 | element 7 |
| 12 | -48.059 | 18.494 | air |  |
| 13 | infinity | 26.927 | air | stop |
| 14 | 188.026 | 5.213 | 1.497 / 81.6 | element 8 |
| 15 | -69.841 | 0.1 | air |  |
| 16 | 69.149 | 7.326 | 1.58913 / 61.2 | element 9 |
| 17 | -57.687 | 4.745 | 1.84666 / 23.8 | element 10 |
| 18 | -346.12 | 2.5 | air |  |
| 19 | 564.418 | 1.9 | 1.60562 / 43.7 | element 11 |
| 20 | 42.724 | 3.83 | air |  |
| 21 | 2782.398 | 1.9 | 1.788 / 47.5 | element 12 |
| 22 | 68.41 | 1.977 | air |  |
| 23 | 63.292 | 4.649 | 1.80518 / 25.5 | element 13 |
| 24 | 1242.526 | 66.285679 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.084E-08 | -2.757E-10 | -1.998E-13 | -5.903E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 91.86 | mm | 0.367 | printed | TABLE-US-00024 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 66.29 | mm | 0.265 | printed | TABLE-US-00024 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.6 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
