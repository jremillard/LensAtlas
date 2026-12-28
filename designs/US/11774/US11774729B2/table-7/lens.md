# Wide-angle lens, 9 elements, 1.187 mm, f/1.65

- lens: US11774729B2/table-7
- source: US11774729B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.187
- f_number: 1.65
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 9 elements and 2 aspheric surfaces. The focal length is 1.187 mm at f/1.65, with a half field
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
| 1 | 11.86 | 0.56 | 1.82 / 41 | element 1 |
| 2 | 4.6 | 2.62 | air |  |
| 3 | 10.9 | 0.54 | 1.82 / 37 | element 2 |
| 4 | 3.02 | 3.3 | air |  |
| 5 | -5.38 | 1.51 | 1.49 / 83 | element 3 |
| 6 | 5.78 | 0.78 | air |  |
| 7 | 10.05 | 2.07 | 1.95 / 32 | element 4 |
| 8 | -10.67 | 4.12 | air |  |
| 9 | 6.81 | 1.76 | 1.51 / 83 | element 5 |
| 10 | -6.87 | 0.19 | air |  |
| 11 | infinity | 0.01 | air | stop |
| 12 | 10.99 | 1.73 | 1.5 / 82.5 | element 6 |
| 13 | -2.66 | 0.46 | 1.846 / 23.77 | element 7 |
| 14 | 19 | 0.17 | air |  |
| 15 | 7.2 | 1.31 | 1.61 / 65.7 | element 8 |
| 16 | -13.21 | 0.09 | air |  |
| 17 | -11.49 | 0.84 | 1.65 / 25 | element 9, asphere |
| 18 | -4.01 | 0.44 | air | asphere |
| 19 | infinity | 0.21 | 1.52 / 64 |  |
| 20 | infinity | 1.86 | air |  |
| 21 | infinity | 0.4 | 1.52 / 64 |  |
| 22 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.888E-03 | -1.055E-03 | 5.734E-04 | -4.461E-05 |
| 18 | -0.135 | -2.764E-05 | -1.244E-03 | 5.021E-04 | -3.238E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.187 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.458108 | mm | 0.0757 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.2325 | mm | 0.0419 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.42976 | mm | 0.0434 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.6934005 | mm | 0.0455 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.993666 | mm | 0.0559 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.4635424 | mm | 0.0357 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.708807 | mm | 0.0217 | printed | TABLE-US-00007 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 7.80165 | mm | 0.0624 | printed | TABLE-US-00007 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 9.01661 | mm | 0.0721 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.35 | mm | 0.0134 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element7` (calculated -2.73149): printed −2.709 is 0.85% off what the
  rounded radii, thickness and index give (−2.731).
