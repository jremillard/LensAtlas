# Camera lens, 10 elements, 89.77 mm, f/2.88

- lens: US9201219B2/table-64
- source: US9201219B2
- example: Table 64, TABLE-US-00064 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.77
- f_number: 2.88
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 89.77 mm at f/2.88, with a
half field of 21.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 305.177 | 2.5 | 1.72916 / 54.7 | element 1 |
| 2 | 41.868 | 14.23 | air |  |
| 3 | 58.765 | 7.2 | 1.7495 / 35.3 | element 2 |
| 4 | infinity | 3.02 | air |  |
| 5 | 63.462 | 10.89 | 1.497 / 81.6 | element 3 |
| 6 | -119.178 | 8.58 | air |  |
| 7 | -117.585 | 1.8 | 1.64769 / 33.8 | element 4 |
| 8 | 101.926 | 4.35 | air |  |
| 9 | infinity | 6.72 | air | stop |
| 10 | -34.067 | 2 | 1.72825 / 28.3 | element 5 |
| 11 | 449.442 | 8.64 | 1.497 / 81.6 | element 6 |
| 12 | -33.304 | 0.25 | air |  |
| 13 | 88.965 | 4.96 | 1.8061 / 40.7 | element 7 |
| 14 | -109.811 | 5.5 | air | asphere |
| 15 | 594.325 | 1.65 | 1.72825 / 28.3 | element 8 |
| 16 | 66.581 | 5.54 | air |  |
| 17 | 120.345 | 5.3 | 1.80518 / 25.5 | element 9 |
| 18 | -77.738 | 6.24 | air |  |
| 19 | -60.917 | 1.65 | 1.64769 / 33.8 | element 10 |
| 20 | 185.828 | 67.369818 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.192E-06 | 1.752E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.77 | mm | 0.359 | printed | TABLE-US-00064 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.37 | mm | 0.269 | printed | TABLE-US-00064 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.2 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00064 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
