# Camera lens, 9 elements, 48.57 mm, f/3.56

- lens: US11442245B2/example-1
- source: US11442245B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.57
- f_number: 3.56
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 48.57 mm at f/3.56, with a half field of 30.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.042 | 1.03 | 1.64769 / 33.84 | element 1 |
| 2 | 16.036 | 3.44 | 1.8707 / 40.73 | element 2 |
| 3 | 90.657 | 3.21 | air |  |
| 4 | infinity | 6.76 | air | stop |
| 5 | -29.212 | 1.01 | 1.61293 / 37.01 | element 3 |
| 6 | 21.196 | 3.89 | 1.883 / 39.22 | element 4 |
| 7 | -30.375 | 1 | air |  |
| 8 | -16.556 | 1.05 | 1.54814 / 45.83 | element 5 |
| 9 | 45.149 | 5.26 | 1.6516 / 58.55 | element 6 |
| 10 | -18.741 | 1.19 | air |  |
| 11 | -22.131 | 1.5 | 1.7725 / 49.5 | element 7, asphere |
| 12 | -25.008 | 5.46 | air | asphere |
| 13 | -24.341 | 3.63 | 1.84667 / 23.79 | element 8 |
| 14 | -117.508 | 4.62 | air |  |
| 15 | infinity | 4.86 | 2.001 / 29.13 | element 9 |
| 16 | -62.542 | 18.83 | air |  |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.303282 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 6.9329378E-05 | -1.1194555E-05 | 1.0209655E-06 | 4.710019E-08 | -4.7484147E-09 | -3.7046349E-10 | -1.6184739E-11 |
| 12 | 0 | 9.3215004E-05 | -1.5152273E-05 | 1.6898484E-06 | 1.1019899E-08 | -5.9591306E-09 | -3.712065E-10 | 8.5503067E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 11 | 2.1199506E-12 | 1.9561961E-13 | 5.5631129E-15 | -2.0998957E-16 | 1.0517148E-16 | -1.6198261E-17 | -3.1633953E-18 |
| 12 | 2.0154094E-12 | 2.1470193E-13 | 5.7714951E-15 | -8.49189E-16 | -1.6311106E-16 | -5.2589862E-18 | -2.6370718E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 11 | 3.6331743E-19 | -8.3331366E-21 | 2.3412194E-23 |
| 12 | -1.6585141E-20 | 2.6087053E-20 | -1.4985752E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.57 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.01 | mm | 0.088 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
