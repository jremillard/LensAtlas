# Wide-angle lens, 7 elements, 6.394 mm, f/1.6

- lens: US10295785B2/embodiment-4
- source: US10295785B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.394
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.394 mm at
f/1.6, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.044 | air | stop |
| 2 | 12.04059474 | 1.13 | 1.565 / 58 | element 1, asphere |
| 3 | 385.2806204 | 0.561 | air | asphere |
| 4 | 6.701006058 | 0.373 | 1.661 / 20.4 | element 2, asphere |
| 5 | 4.471826758 | 0.159 | air | asphere |
| 6 | 7.229505064 | 1.778 | 1.565 / 58 | element 3, asphere |
| 7 | -22.01447052 | 0.433 | air | asphere |
| 8 | -4.153577955 | 1.87 | 1.565 / 58 | element 4, asphere |
| 9 | -3.757419161 | 0.05 | air | asphere |
| 10 | -14.29842415 | 0.855 | 1.565 / 58 | element 5, asphere |
| 11 | -3.484805726 | 0.05 | air | asphere |
| 12 | 2.910537943 | 0.909 | 1.661 / 20.4 | element 6, asphere |
| 13 | 1.727903131 | 1.102 | air | asphere |
| 14 | 2.776337406 | 0.2 | 1.583 / 30.2 | element 7, asphere |
| 15 | 2.386121079 | 1.8 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.166 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -50 | 8.830973E-04 | -8.50189E-04 | 9.219905E-05 | -1.531279E-05 |
| 3 | -50 | -7.213483E-03 | -2.757406E-04 | -1.329887E-05 | -3.739223E-06 |
| 4 | -50 | -1.259538E-03 | -1.7652E-03 | 1.264264E-04 | -1.735637E-05 |
| 5 | -23.95005 | -1.168592E-03 | -6.681966E-04 | 2.0951E-05 | -1.33815E-07 |
| 6 | -48.12195 | -4.413398E-03 | 2.74077E-05 | 1.275517E-06 | 3.930858E-07 |
| 7 | -28.70525 | -3.51313E-03 | -4.21511E-05 | -1.587286E-05 | 1.046401E-06 |
| 8 | -4.863998 | -3.178866E-03 | 1.248771E-04 | 1.359462E-05 | -4.227925E-07 |
| 9 | -0.3742042 | -1.13094E-04 | -4.047841E-05 | 9.299991E-06 | 1.934461E-07 |
| 10 | 8.794064 | 2.188802E-03 | 3.13258E-05 | -9.304038E-07 | 2.392809E-08 |
| 11 | -5.12238 | 2.811609E-03 | -1.148146E-05 | -5.762446E-07 | -1.662411E-08 |
| 12 | -3.833102 | -2.760246E-03 | -9.62102E-05 | 4.093621E-06 | -1.938157E-07 |
| 13 | -2.854968 | -3.391293E-03 | 4.741968E-05 | 2.633803E-07 | -9.286889E-09 |
| 14 | -32.33707 | -8.670047E-04 | 1.012698E-05 | 1.158592E-07 | -1.243154E-09 |
| 15 | -17.06697 | 5.920706E-05 | -2.099051E-05 | 2.734079E-07 | -8.109272E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3942 | mm | 0.0256 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 21.91 | mm | 0.175 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.61 | mm | 0.173 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.82 | mm | 0.0786 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.67 | mm | 0.205 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.9 | mm | 0.0632 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.21 | mm | 0.0737 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -35.71 | mm | 0.286 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -21.7874): patent computes focal lengths at 555 nm;
  the table's indices are d-line (about 1% for high-dispersion elements).
