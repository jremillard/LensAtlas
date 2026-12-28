# Miniature camera lens, 6 elements, 6.17 mm, f/2.45

- lens: US9304295B2/embodiment-6
- source: US9304295B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.17
- f_number: 2.45
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.17 mm at f/2.45, with a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.739 | 0.286 | 1.632 / 23.4 | element 1, asphere |
| 2 | 3.752 | 0.125 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 2.771 | 0.796 | 1.544 / 55.9 | element 2, asphere |
| 5 | 7.198 | 0.394 | air | asphere |
| 6 | 2.825 | 0.587 | 1.544 / 55.9 | element 3, asphere |
| 7 | 14.65 | 0.585 | air | asphere |
| 8 | -2.748 | 0.747 | 1.639 / 23.5 | element 4, asphere |
| 9 | -5.077 | 0.06 | air | asphere |
| 10 | 3.445 | 0.28 | 1.64 / 23.3 | element 5, asphere |
| 11 | 3.299 | 0.967 | air | asphere |
| 12 | 3.179 | 1.372 | 1.535 / 56.3 | element 6, asphere |
| 13 | 2.564 | 0.85 | air | asphere |
| 14 | infinity | 0.34 | 1.517 / 64.2 |  |
| 15 | infinity | 0.641 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -48.693 | -1.7748E-02 | 7.5643E-03 | -1.0975E-02 | 4.0326E-03 | -5.0452E-04 | 0 | 0 |
| 2 | -2.8332 | -7.7807E-02 | 7.3853E-02 | -5.6385E-02 | 2.0937E-02 | -3.098E-03 | 0 | 0 |
| 4 | 0.36161 | -5.8234E-02 | 5.9032E-02 | -4.0725E-02 | 1.5638E-02 | -3.3088E-03 | 2.683E-04 | 0 |
| 5 | 14.291 | -6.5405E-02 | 1.2874E-02 | 3.8179E-03 | -5.811E-03 | 1.9526E-03 | -2.5728E-04 | 0 |
| 6 | 0.61229 | -3.9127E-02 | 1.3873E-03 | -1.0536E-03 | 6.1985E-05 | -4.9553E-04 | 1.1935E-04 | 0 |
| 7 | 2.5985 | 3.3156E-03 | -5.0504E-03 | 2.4178E-03 | -1.187E-03 | -1.9033E-05 | 3.9995E-05 | 0 |
| 8 | -0.2345 | -3.1635E-02 | 9.8804E-03 | 1.0079E-02 | -7.0563E-03 | 1.7474E-03 | -1.4967E-04 | 0 |
| 9 | 1.2295 | -5.6067E-02 | 2.6284E-02 | -5.3457E-03 | 6.7156E-04 | -1.2543E-04 | 2.2599E-05 | 0 |
| 10 | -9.8846 | 5.5145E-03 | -1.1263E-02 | 2.3759E-03 | -2.8505E-04 | -9.0074E-06 | 1.6753E-06 | 0 |
| 11 | -9.9985 | 2.8886E-02 | -2.3548E-02 | 7.2924E-03 | -1.459E-03 | 1.7611E-04 | -1.1655E-05 | 3.4304E-07 |
| 12 | -9.8432 | -2.8491E-02 | 1.688E-03 | 1.6134E-04 | -8.4934E-05 | 8.4413E-06 | -1.0805E-07 | -7.889E-09 |
| 13 | -0.91737 | -4.343E-02 | 7.1816E-03 | -1.0398E-03 | 1.0506E-04 | -6.9781E-06 | 2.6851E-07 | -4.5114E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0247 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.17 | mm | 0.145 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.78 | mm | 0.0622 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.32 | mm | 0.0506 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.72 | mm | 0.0858 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -476.85 | mm | 3.81 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -111.03 | mm | 0.888 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -483.449): very weak element (R 3.445/3.299); rounded
  table values give -483.4 against -476.85.
