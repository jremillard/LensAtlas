# Zoom lens, 19 elements, 12.4 to 57.998 mm, f/3.52 to 5.79

- lens: US8004585B2/embodiment-21
- source: US8004585B2
- example: Embodiment 21, TABLE-US-00082 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 57.998
- f_number: 3.52 to 5.79
- half_field_deg: 44.37 to 10.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 19 elements and 3 aspheric surfaces. The focal length is 12.4
to 57.998 mm at f/3.52 to 5.79, with a half field of 44.37 to 10.52 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d21 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.3998 | 3.51704 | 44.3687 | 0.3052 | 12.1104 | 2.4896 | 5.4594 | 14.9659 |
| 2 | 26.8163 | 4.95475 | 22.0462 | 12.6295 | 5.3002 | 3.8216 | 1.0309 | 25.423053 |
| 3 | 57.9982 | 5.78611 | 10.5177 | 25.7437 | 1.1 | 4.2216 | 0.7 | 35.494658 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.8355 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 66.6146 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 66.6146 | 4.9316 | 1.62299 / 58.1 | element 3 |
| 4 | -249.7859 | 0.1 | air |  |
| 5 | 34.411 | 4.2839 | 1.72916 / 54.7 | element 4 |
| 6 | 80.1385 | d6 | air |  |
| 7 | 35 | 0.7 | 1.883 / 40.8 | element 5 |
| 8 | 8.7033 | 5.2518 | air |  |
| 9 | -23.4837 | 0.7 | 1.883 / 40.8 | element 6 |
| 10 | 33.3819 | 0.1 | air |  |
| 11 | 18.8181 | 3.4793 | 1.84666 / 23.8 | element 7 |
| 12 | -19.4451 | 0.3982 | air |  |
| 13 | -14.8246 | 0.7 | 1.8061 / 40.7 | element 8 |
| 14 | -147.3588 | d14 | air |  |
| 15 | 111.2919 | 1.5 | 1.66547 / 55.2 | element 9, asphere |
| 16 | -31.2318 | d16 | air | asphere |
| 17 | infinity | 1.5 | air | stop |
| 18 | 11.7129 | 2.9037 | 1.84666 / 23.8 | element 10 |
| 19 | 8.0867 | 0.01 | 1.56732 / 42.8 | element 11 |
| 20 | 8.0867 | 1.5714 | 1.51805 / 55.3 | element 12 |
| 21 | 13.4963 | d21 | air |  |
| 22 | 16.956 | 3.2677 | 1.60602 / 57.4 | element 13, asphere |
| 23 | -26.9434 | 0.2 | air |  |
| 24 | 32.2938 | 0.7 | 1.84666 / 23.8 | element 14 |
| 25 | 11.9158 | 0.01 | 1.56732 / 42.8 | element 15 |
| 26 | 11.9158 | 5.6497 | 1.60328 / 61.3 | element 16 |
| 27 | -9.8943 | 0.01 | 1.56732 / 42.8 | element 17 |
| 28 | -9.8943 | 0.7 | 1.7725 / 49.6 | element 18 |
| 29 | 19.1034 | 4.48 | air |  |
| 30 | 35.0604 | 2.0276 | 1.84666 / 23.8 | element 19 |
| 31 | -284.6979 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -8.51215E-05 | 0 | 0 | 0 |
| 16 | 0 | -6.08697E-05 | -1.29115E-07 | 1.22762E-08 | -2.78378E-10 |
| 22 | 1.81114 | -8.25524E-05 | -2.20802E-07 | -3.61059E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3998 | mm | 0.0496 | printed | TABLE-US-00082 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.96629 | mm | 0.0599 | printed | TABLE-US-00082 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.3687 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00082 or the text next to it |
| f_2 | focal length | position 2 | 26.8163 | mm | 0.107 | printed | TABLE-US-00082 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.42375 | mm | 0.102 | printed | TABLE-US-00082 or the text next to it |
| f_3 | focal length | position 3 | 57.9982 | mm | 0.232 | printed | TABLE-US-00082 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.49561 | mm | 0.142 | printed | TABLE-US-00082 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
