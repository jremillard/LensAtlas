# Wide-angle lens, 6 elements, 2.465 mm, f/1.6

- lens: US9588320B1/embodiment-3
- source: US9588320B1
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.465
- f_number: 1.6
- half_field_deg: 89.94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 8 aspheric surfaces. The focal length is 2.465 mm at f/1.6,
with a half field of 89.94 degrees.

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
- Half field: 89.9432 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.03346755 | 1.361 | 1.497 / 81.61 | element 1 |
| 2 | 7.080166733 | 3.452 | air |  |
| 3 | 21.57315989 | 1.241 | 1.565 / 58 | element 2, asphere |
| 4 | 3.352706221 | 2.381 | air | asphere |
| 5 | 11.50202447 | 9.858 | 2.003 / 19.32 | element 3 |
| 6 | 9.563819405 | 0.161 | air |  |
| 7 | infinity | -0.063 | air | stop |
| 8 | 10.29883571 | 2.175 | 1.565 / 58 | element 4, asphere |
| 9 | -5.532072655 | 0.05 | air | asphere |
| 10 | 8.11917442 | 2.839 | 1.565 / 58 | element 5, asphere |
| 11 | -14.44016567 | 2.451 | air | asphere |
| 12 | 5.371272526 | 2.316 | 1.65 / 21.4 | element 6, asphere |
| 13 | 6.014934648 | 0.7 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.8195718 | -1.32598E-05 | -2.112071E-06 | -6.328691E-08 | -5.871E-11 |
| 4 | -0.5688209 | 9.593373E-05 | -4.373967E-05 | 4.055646E-07 | -1.636916E-07 |
| 8 | -17.64587 | -1.779197E-03 | -1.872811E-04 | -6.426439E-05 | 9.550148E-07 |
| 9 | 2.567979 | 2.591706E-04 | 2.262367E-05 | -7.991506E-07 | 6.764353E-07 |
| 10 | -2.47389 | -2.143595E-04 | 2.139881E-05 | -6.463125E-07 | -1.103405E-07 |
| 11 | 5.795397 | -1.8231E-03 | 4.687521E-05 | -1.739954E-06 | -3.340022E-08 |
| 12 | -4.261439 | -1.445403E-03 | -1.829623E-04 | -1.048651E-05 | -4.245459E-07 |
| 13 | -2.712638 | -1.528489E-03 | -1.042897E-04 | -3.059272E-06 | 1.466901E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.46546 | mm | 0.00986 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.334 | mm | 0.131 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.181 | mm | 0.0574 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 35.994 | mm | 0.288 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.682 | mm | 0.0535 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.607 | mm | 0.0769 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 31.585 | mm | 0.253 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 4 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element3` (calculated 36.5803), `f_element6` (calculated 31.9432): element
  focal length computed at the 555 nm reference wavelength while the listed index/Abbe are d-line
  values; high-dispersion element differs by 1-2%.
