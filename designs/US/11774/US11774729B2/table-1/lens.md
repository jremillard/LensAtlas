# Wide-angle lens, 9 elements, 1.217 mm, f/1.64

- lens: US11774729B2/table-1
- source: US11774729B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.217
- f_number: 1.64
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 9 elements and 2 aspheric surfaces. The focal length is 1.217 mm at f/1.64, with a half field
of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.01 | 0.56 | 1.89 / 41 | element 1 |
| 2 | 4.86 | 2.62 | air |  |
| 3 | 11.69 | 0.46 | 1.89 / 41 | element 2 |
| 4 | 3.12 | 3.26 | air |  |
| 5 | -4.71 | 1.61 | 1.5 / 83 | element 3 |
| 6 | 5.51 | 0.78 | air |  |
| 7 | 10.08 | 2.07 | 1.96 / 32 | element 4 |
| 8 | -10.65 | 3.65 | air |  |
| 9 | 6.62 | 2.38 | 1.5 / 83 | element 5 |
| 10 | -6.97 | 0.18 | air |  |
| 11 | infinity | 0.01 | air | stop |
| 12 | 11.34 | 1.72 | 1.5 / 83 | element 6 |
| 13 | -2.66 | 0.4 | 1.846 / 23.77 | element 7 |
| 14 | 20.13 | 0.12 | air |  |
| 15 | 7.35 | 1.29 | 1.6 / 68 | element 8 |
| 16 | -13.04 | 0.09 | air |  |
| 17 | -11.95 | 0.83 | 1.64 / 25 | element 9, asphere |
| 18 | -4.01 | 0.63 | air | asphere |
| 19 | infinity | 0.21 | 1.52 / 64 |  |
| 20 | infinity | 1.88 | air |  |
| 21 | infinity | 0.4 | 1.52 / 64 |  |
| 22 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.825E-03 | -1.053E-03 | 5.725E-04 | -4.367E-05 |
| 18 | -0.127 | -3.311E-05 | -1.245E-03 | 4.998E-04 | -3.294E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.217 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.1254 | mm | 0.089 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.8799 | mm | 0.039 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.81402 | mm | 0.0385 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.638931 | mm | 0.0451 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.197634 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.487844 | mm | 0.0359 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.7349 | mm | 0.0219 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 8.0063 | mm | 0.0641 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 8.9909 | mm | 0.0719 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.57 | mm | 0.0143 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
