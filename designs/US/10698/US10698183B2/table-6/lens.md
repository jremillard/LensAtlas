# Wide-angle lens, 7 elements, 4.958 mm, f/1.6

- lens: US10698183B2/table-6
- source: US10698183B2
- example: Table 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.958
- f_number: 1.6
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 4.958 mm at f/1.6, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.257 | 1.994 | 1.77377 / 47.2 | element 1, asphere |
| 2 | 2.732 | 2.689 | air | asphere |
| 3 | -5.319 | 2.345 | 1.95375 / 32.3 | element 2 |
| 4 | -7.257 | -0.246 | air |  |
| 5 | infinity | 1.455 | air | stop |
| 6 | 1209.481 | 4.003 | 1.90366 / 31.3 | element 3 |
| 7 | -15.648 | 0.105 | air |  |
| 8 | infinity | 0.828 | air |  |
| 9 | 8.942 | 4.003 | 1.4971 / 81.6 | element 4, asphere |
| 10 | -10.203 | 0.105 | air | asphere |
| 11 | -101.914 | 0.632 | 1.84666 / 23.8 | element 5 |
| 12 | 8.111 | 3.698 | 1.4971 / 81.6 | element 6 |
| 13 | -11.646 | -0.673 | air |  |
| 14 | infinity | 1.919 | air |  |
| 15 | 9.081 | 2.267 | 1.55332 / 71.7 | element 7, asphere |
| 16 | 14.492 | 3.907 | air | asphere |
| 17 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.1975 | -1.95794E-03 | -2.59403E-05 | 2.86594E-06 | -7.64117E-08 | 6.77581E-10 |
| 2 | -0.6714 | -2.68881E-03 | -6.9974E-05 | 3.64073E-05 | -4.75724E-06 | 3.99783E-07 |
| 9 | 0 | -1.19557E-04 | 6.14423E-06 | 7.61944E-07 | -3.46679E-08 | 7.48091E-10 |
| 10 | 0 | 5.0746E-04 | 1.65691E-05 | 2.89317E-07 | -8.17899E-09 | 5.1057E-10 |
| 15 | 0 | -1.06898E-03 | 2.44815E-05 | -1.50059E-06 | 5.78279E-08 | -7.12154E-10 |
| 16 | 0 | -2.02213E-03 | 4.43963E-05 | -1.63109E-06 | 6.26059E-08 | -7.86905E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.958 | mm | 0.0198 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 60 deg | 4.032 | mm | 0.0806 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
