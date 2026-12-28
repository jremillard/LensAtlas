# Wide-angle lens, 9 elements, 1.189 mm, f/1.65

- lens: US11774729B2/table-4
- source: US11774729B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.189
- f_number: 1.65
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 9 elements and 2 aspheric surfaces. The focal length is 1.189 mm at f/1.65, with a half field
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
| 1 | 11.4 | 0.56 | 1.89 / 41 | element 1 |
| 2 | 4.86 | 2.62 | air |  |
| 3 | 11.67 | 0.46 | 1.86 / 37 | element 2 |
| 4 | 3.12 | 3.26 | air |  |
| 5 | -5.4 | 1.61 | 1.49 / 80 | element 3 |
| 6 | 5.7 | 0.78 | air |  |
| 7 | 10.06 | 2.06 | 1.95 / 32 | element 4 |
| 8 | -10.63 | 4.14 | air |  |
| 9 | 6.83 | 1.88 | 1.51 / 83 | element 5 |
| 10 | -6.84 | 0.21 | air |  |
| 11 | infinity | 0.01 | air | stop |
| 12 | 11.36 | 1.73 | 1.5 / 82.6 | element 6 |
| 13 | -2.66 | 0.45 | 1.846 / 23.77 | element 7 |
| 14 | 19.78 | 0.17 | air |  |
| 15 | 7.36 | 1.29 | 1.61 / 65 | element 8 |
| 16 | -13.2 | 0.09 | air |  |
| 17 | -11.93 | 0.83 | 1.65 / 25 | element 9, asphere |
| 18 | -4.02 | 0.63 | air | asphere |
| 19 | infinity | 0.21 | 1.52 / 64 |  |
| 20 | infinity | 1.65 | air |  |
| 21 | infinity | 0.4 | 1.52 / 64 |  |
| 22 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.929E-03 | -1.064E-03 | 5.7306E-04 | -4.426E-05 |
| 18 | -0.151 | 1.919E-05 | -1.235E-03 | 5.029E-04 | -3.249E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.189 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.867099 | mm | 0.0789 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.0552 | mm | 0.0404 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.38907 | mm | 0.0431 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.6874316 | mm | 0.0455 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.0133992 | mm | 0.0561 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.4849475 | mm | 0.0359 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.723186 | mm | 0.0218 | printed | TABLE-US-00004 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 7.91756 | mm | 0.0633 | printed | TABLE-US-00004 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 8.87959 | mm | 0.071 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.34 | mm | 0.0134 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element7` (calculated -2.74626): printed −2.723 is 0.85% off what the
  rounded radii, thickness and index give (−2.746).
- **Doubtful value** `f_element9` (calculated 8.95748): index printed to two decimals (1.65) and
  rounded radii give 8.957, not 8.880.
