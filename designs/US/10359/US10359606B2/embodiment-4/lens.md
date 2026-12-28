# Camera lens, 7 elements, 20.215 mm, f/1.6

- lens: US10359606B2/embodiment-4
- source: US10359606B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.215
- f_number: 1.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 20.215 mm at
f/1.6, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.459 | air | stop |
| 2 | 7.00386366 | 5.601 | 1.565 / 58 | element 1, asphere |
| 3 | -24.31110037 | 0.05 | air | asphere |
| 4 | 45.90029251 | 0.3 | 1.661 / 20.4 | element 2, asphere |
| 5 | 54.77832667 | 0.05 | air | asphere |
| 6 | 67.70886003 | 0.326 | 1.661 / 20.4 | element 3, asphere |
| 7 | 9.724386101 | 1.582 | air | asphere |
| 8 | 15.11627991 | 0.805 | 1.514 / 56.8 | element 4, asphere |
| 9 | 9.465451841 | 2.206 | air | asphere |
| 10 | 14.25621175 | 0.829 | 1.661 / 20.4 | element 5, asphere |
| 11 | 17.86421754 | 2.323 | air | asphere |
| 12 | -16.96849987 | 0.881 | 1.565 / 58 | element 6, asphere |
| 13 | 31.40453832 | 0.433 | air | asphere |
| 14 | 16.36028564 | 1.758 | 1.661 / 20.4 | element 7, asphere |
| 15 | 27.80432036 | 0.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 2.171 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1809138 | -1.329363E-05 | -1.163205E-06 | 4.497677E-08 | -1.693399E-09 |
| 3 | -30.76996 | 2.946445E-04 | -1.728447E-06 | -5.359113E-08 | 1.168999E-09 |
| 4 | 0.20171 | -2.377517E-04 | 8.870397E-06 | 2.97917E-07 | -6.795876E-09 |
| 5 | 20.64606 | 6.121873E-04 | 3.78079E-08 | 9.859914E-09 | 1.622781E-08 |
| 6 | 49.37361 | 5.733525E-04 | 1.839468E-05 | 6.010309E-08 | 1.710851E-08 |
| 7 | 1.962423 | -4.993617E-04 | 2.605521E-05 | 3.333354E-07 | 7.234915E-08 |
| 8 | 2.170633 | -8.219639E-04 | -8.131488E-06 | 2.902613E-06 | -2.311871E-08 |
| 9 | -1.474257 | -1.785897E-03 | 8.379151E-06 | 1.552936E-06 | -6.36933E-08 |
| 10 | -15.48409 | -1.849951E-03 | -6.877626E-05 | -6.417975E-06 | 1.894795E-07 |
| 11 | -16.18086 | -1.530702E-03 | -3.797128E-05 | -4.749987E-06 | 2.652869E-07 |
| 12 | 11.89178 | -2.650959E-03 | -1.322045E-05 | 2.613703E-07 | -8.783248E-08 |
| 13 | 25.61016 | -2.564149E-03 | -7.910179E-06 | 3.184314E-07 | -1.781698E-08 |
| 14 | -5.906104 | -1.28298E-03 | 2.745492E-05 | -4.807726E-07 | 3.607162E-09 |
| 15 | -50 | -1.472775E-03 | 3.140073E-05 | -4.457155E-07 | 1.496984E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.2155 | mm | 0.0809 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.257 | mm | 0.0821 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 419.064 | mm | 3.35 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.068 | mm | 0.137 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -51.604 | mm | 0.413 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 96.945 | mm | 0.776 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -19.309 | mm | 0.154 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 56.159 | mm | 0.449 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 20 deg | 7.5 | mm | 0.15 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element2` (calculated 422.771), `f_element3` (calculated -17.2174),
  `f_element5` (calculated 97.841), `f_element7` (calculated 56.67): patent's element focal lengths
  are at 555 nm, the table index is at the d line (about 1% difference).
