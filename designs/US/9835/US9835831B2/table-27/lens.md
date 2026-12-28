# Miniature camera lens, 7 elements, 8.161 mm, f/1.2

- lens: US9835831B2/table-27
- source: US9835831B2
- example: Table 27, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.161
- f_number: 1.2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 8.161 mm at
f/1.2, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5004 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.49584781 | 6.025 | 1.565 / 58 | element 1, asphere |
| 2 | -7.889849611 | 0.05 | air | asphere |
| 3 | 6.202752831 | 1.682 | 1.65 / 21.4 | element 2, asphere |
| 4 | 5.057989171 | 0.631 | air | asphere |
| 5 | 8.240060359 | 1.212 | 1.514 / 56.8 | element 3, asphere |
| 6 | 21.84929863 | 0.068 | air | asphere |
| 7 | infinity | 0.629 | air | stop |
| 8 | -6.108818989 | 0.488 | 1.65 / 21.4 | element 4, asphere |
| 9 | -9.157845181 | 0.326 | air | asphere |
| 10 | 20.67646082 | 3.348 | 1.565 / 58 | element 5, asphere |
| 11 | -10.32046019 | 1.729 | air | asphere |
| 12 | -176.4958843 | 0.903 | 1.565 / 58 | element 6, asphere |
| 13 | -6.934869515 | 2.265 | air | asphere |
| 14 | -8.974395123 | 0.802 | 1.65 / 21.4 | element 7, asphere |
| 15 | 14.60939939 | 0.8 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.347 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.207639 | 1.787113E-05 | 1.852201E-07 | 5.48601E-09 | -4.623E-11 | -1.5E-13 | 0 |
| 2 | -8.299802 | 3.826449E-05 | 1.05024E-06 | 3.22327E-09 | 7.7925E-10 | -2.228E-11 | 1.4E-13 |
| 3 | -2.006712 | -2.135562E-04 | 3.067715E-05 | -9.728463E-07 | 4.669697E-08 | 2.4971E-09 | -7.056E-11 |
| 4 | 0.02810153 | -3.588632E-03 | 1.644906E-04 | -1.408052E-06 | -1.070802E-07 | 6.63767E-09 | 1.20499E-09 |
| 5 | 0.0721931 | 1.03732E-03 | -5.241587E-05 | 2.694087E-06 | 8.063412E-08 | -6.67301E-09 | -5.1211E-10 |
| 6 | 25.24126 | -1.204794E-03 | -9.277654E-05 | 1.860634E-06 | 9.902109E-08 | -2.37454E-09 | -4.034E-11 |
| 8 | -8.361677 | 2.089626E-03 | -4.819963E-07 | -1.817734E-06 | 3.982788E-08 | 8.88723E-09 | -4.539E-11 |
| 9 | -19.96249 | 3.783662E-03 | 2.054378E-05 | 9.686901E-07 | 1.722921E-08 | -3.36461E-09 | -1.5021E-10 |
| 10 | 23.17494 | -1.570957E-03 | -2.582997E-05 | 2.275732E-07 | -4.870903E-08 | -3.4796E-10 | 2.2798E-10 |
| 11 | -2.880295 | -1.788279E-03 | -2.522595E-05 | -7.370659E-07 | 2.987693E-08 | 7.5047E-10 | -1.2493E-10 |
| 12 | -50 | -7.011103E-04 | -8.941617E-06 | -6.887843E-07 | -2.363911E-08 | 3.593E-11 | 7.625E-11 |
| 13 | -3.731277 | 3.908411E-04 | -1.004588E-05 | 6.89274E-09 | -5.87878E-09 | -5.4098E-10 | 5.881E-11 |
| 14 | 1.196856 | -1.217226E-03 | 2.950368E-05 | 3.805125E-07 | -1.304821E-08 | -6.4745E-10 | 6.51E-12 |
| 15 | -50 | -8.358329E-04 | -6.544913E-06 | -3.514799E-08 | 5.7939E-10 | 2.02E-11 | 6.1E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.1614 | mm | 0.0326 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 30.531 | mm | 0.244 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.901 | mm | 0.199 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -29.889 | mm | 0.239 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.64 | mm | 0.101 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.712 | mm | 0.102 | printed | TABLE-US-00027 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.369 | mm | 0.067 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element7` (calculated -8.43978): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
