# Camera lens, 6 elements, 10.513 mm, f/1.6

- lens: US10228545B2/embodiment-5
- source: US10228545B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.513
- f_number: 1.6
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 10.513 mm at
f/1.6, with a half field of 25 degrees.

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
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.692 | air | stop |
| 2 | 3.877615418 | 2.54 | 1.565 / 58 | element 1, asphere |
| 3 | -129.3407665 | 0.05 | air | asphere |
| 4 | 6.414198 | 0.362 | 1.661 / 20.4 | element 2, asphere |
| 5 | 3.270349432 | 0.724 | air | asphere |
| 6 | 3.533487718 | 0.47 | 1.514 / 56.8 | element 3, asphere |
| 7 | 3.362773927 | 2.009 | air | asphere |
| 8 | -20.82890083 | 0.648 | 1.607 / 26.6 | element 4, asphere |
| 9 | -4.322997793 | 0.103 | air | asphere |
| 10 | -3.036398475 | 0.994 | 1.583 / 30.2 | element 5, asphere |
| 11 | -2.833264921 | 0.835 | air | asphere |
| 12 | -8.727690602 | 0.446 | 1.583 / 30.2 | element 6, asphere |
| 13 | 6.730072799 | 0.1 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 1.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2950968 | 3.191084E-04 | 2.024806E-05 | 9.688342E-07 | -4.895013E-08 |
| 3 | 47.10492 | -4.328776E-05 | 1.106594E-04 | -9.171343E-06 | 2.953369E-07 |
| 4 | -17.33302 | -2.483987E-03 | 4.582057E-04 | 9.073706E-07 | -1.27167E-06 |
| 5 | 0.1624179 | -1.312795E-02 | 1.94501E-03 | -2.180301E-04 | 2.144731E-05 |
| 6 | 0.2364643 | -1.271476E-02 | -2.474456E-04 | -9.101017E-06 | 1.072091E-05 |
| 7 | -1.059159 | -8.992148E-03 | -4.332212E-04 | 5.638924E-05 | -1.295036E-06 |
| 8 | 49.98634 | -5.958413E-03 | -1.947507E-03 | -4.392291E-05 | -6.215995E-06 |
| 9 | 0.8251807 | 7.537194E-03 | -1.313167E-03 | -8.986524E-05 | 2.111806E-05 |
| 10 | -2.212406 | 8.926751E-03 | -5.782368E-04 | -2.346169E-05 | 8.099462E-07 |
| 11 | -3.678905 | 7.913123E-04 | -2.555557E-04 | -5.228826E-05 | 3.52989E-06 |
| 12 | 0.1729514 | 4.354459E-04 | -2.834922E-04 | 2.064386E-05 | -3.881701E-07 |
| 13 | -37.52355 | -5.26183E-03 | 1.981142E-04 | -1.17067E-05 | 2.117765E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.513 | mm | 0.0421 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.688 | mm | 0.0535 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.49 | mm | 0.0839 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2125.4 | mm | 17 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.796 | mm | 0.0704 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 25.712 | mm | 0.206 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.411 | mm | 0.0513 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -10.579): printed -10.490 is the value at the 555 nm
  reference wavelength; the table's d-line index gives -10.579.
- **Doubtful value** `f_element3` (calculated -2073.36): printed -2125.4 is the value at the 555 nm
  reference wavelength; the table's d-line index gives -2073.3.
- **Doubtful value** `f_element5` (calculated 25.9241): printed 25.712 is the value at the 555 nm
  reference wavelength; the table's d-line index gives 25.924.
