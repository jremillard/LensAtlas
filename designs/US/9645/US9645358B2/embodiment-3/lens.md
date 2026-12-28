# Miniature camera lens, 6 elements, 4.569 mm, f/1.8

- lens: US9645358B2/embodiment-3
- source: US9645358B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.569
- f_number: 1.8
- half_field_deg: 40.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.569 mm at
f/1.8, with a half field of 40.01 degrees.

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
- Half field: 40.013 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air | stop |
| 2 | infinity | -0.447 | air |  |
| 3 | 2.129178719 | 0.635 | 1.565 / 58 | element 1, asphere |
| 4 | 15.77915859 | 0.145 | air | asphere |
| 5 | 4.816915274 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 6 | 2.500055121 | 0.544 | air | asphere |
| 7 | -71.17282875 | 0.604 | 1.565 / 58 | element 3, asphere |
| 8 | -3.053572928 | 0.135 | air | asphere |
| 9 | -2.04825357 | 0.23 | 1.565 / 54.5 | element 4, asphere |
| 10 | -4.018506261 | 0.654 | air | asphere |
| 11 | 6.834638084 | 0.758 | 1.544 / 55.9 | element 5, asphere |
| 12 | -2.469632806 | 0.551 | air | asphere |
| 13 | -2.873617191 | 0.403 | 1.543 / 56.5 | element 6, asphere |
| 14 | 2.652866815 | 0.4 | air | asphere |
| 15 | infinity | 0.2 | 1.517 / 64.2 |  |
| 16 | infinity | 0.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.1676846 | 1.909695E-03 | 2.404175E-03 | -1.68929E-03 | 1.138219E-03 | 0 | 0 |
| 4 | -30.03059 | -9.001132E-03 | 1.16053E-02 | -2.079612E-03 | -3.374075E-04 | 0 | 0 |
| 5 | -50 | -1.946733E-02 | 1.897947E-02 | -1.361008E-04 | -3.1408E-03 | 0 | 0 |
| 6 | -9.286212 | 1.446702E-02 | 2.190639E-02 | -5.394034E-03 | 2.175819E-03 | 0 | 0 |
| 7 | 42.76897 | -3.480237E-02 | -9.682224E-03 | -1.589135E-03 | -1.107965E-05 | 0 | 0 |
| 8 | 3.028528 | 5.313816E-03 | 5.38902E-04 | -2.91045E-03 | 9.385948E-04 | 0 | 0 |
| 9 | -2.819481 | 1.125978E-02 | 3.844265E-03 | 1.110065E-03 | -7.760045E-04 | 0 | 0 |
| 10 | -1.535629 | -1.964083E-03 | 2.798811E-03 | 4.612556E-04 | -8.249316E-06 | 0 | 0 |
| 11 | -37.32139 | -6.726646E-03 | 2.37051E-04 | -8.400961E-05 | -2.744622E-05 | -1.586038E-06 | 5.799037E-07 |
| 12 | -7.329203 | 7.049072E-04 | 1.961292E-04 | -8.302125E-05 | -3.002794E-06 | 4.065938E-07 | 1.487783E-07 |
| 13 | -0.2081542 | -5.953699E-03 | 2.174518E-04 | 1.848253E-04 | 1.482995E-05 | 8.081791E-08 | -1.563325E-07 |
| 14 | -16.73806 | -1.204394E-02 | 9.0759E-04 | -7.201617E-05 | -2.028955E-06 | 9.891049E-08 | -4.86052E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.569 | mm | 0.0183 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.271 | mm | 0.0342 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.255 | mm | 0.066 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.611 | mm | 0.0449 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.694 | mm | 0.0616 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.422 | mm | 0.0274 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.469 | mm | 0.0198 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.013 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -8.32205): patent's f2 corresponds to about 555 nm,
  not the d-line indices (same 0.8-0.9% shift for the flint).
