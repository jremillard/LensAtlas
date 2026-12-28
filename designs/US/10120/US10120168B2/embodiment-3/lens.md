# Camera lens, 4 elements, 14.881 mm, f/1.6

- lens: US10120168B2/embodiment-3
- source: US10120168B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.881
- f_number: 1.6
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 14.881 mm at
f/1.6, with a half field of 15 degrees.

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
- Half field: 14.9997 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.625 | air | stop |
| 2 | 5.484975761 | 1.5 | 1.544 / 55.96 | element 1, asphere |
| 3 | 7.548298911 | 0.2 | air | asphere |
| 4 | 7.540292228 | 0.4 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.999008811 | 0.2 | air | asphere |
| 6 | 4.927195088 | 2.957 | 1.544 / 55.96 | element 3, asphere |
| 7 | 24.76276558 | 4.87 | air | asphere |
| 8 | -83.09001282 | 1.981 | 1.66 / 20.4 | element 4, asphere |
| 9 | 15.92921732 | 1.592 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.13 |  |
| 11 | infinity | 1.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.911057 | 1.288762E-03 | -5.616615E-05 | 3.034704E-06 | -1.502639E-07 | 1.24139E-09 |
| 3 | 0 | -1.869559E-03 | 2.963861E-05 | -6.223158E-07 | -4.019777E-08 | 4.6525E-10 |
| 4 | 0 | 1.593663E-03 | -1.529636E-04 | 3.529532E-06 | -2.635198E-09 | -1.063759E-10 |
| 5 | 0 | 2.557932E-04 | -7.819835E-05 | 1.76862E-06 | -3.690125E-08 | -2.433983E-09 |
| 6 | 0 | -3.115811E-03 | 1.372394E-04 | -2.160917E-06 | 2.439687E-08 | -3.704085E-09 |
| 7 | 0 | -4.680647E-04 | 9.812552E-06 | 6.795553E-07 | 1.835976E-08 | 6.682079E-10 |
| 8 | 0 | -6.372441E-03 | -2.505242E-04 | 1.511327E-05 | -2.424801E-06 | -5.334218E-08 |
| 9 | -30.50561 | -4.480463E-03 | 1.850702E-05 | -4.089719E-06 | 1.907314E-07 | -3.990381E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.8808 | mm | 0.0595 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 29.256 | mm | 0.234 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -23.774 | mm | 0.19 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.707 | mm | 0.0857 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.917 | mm | 0.159 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -23.974), `f_element4` (calculated -20.0927): printed
  focal lengths are computed at the 555 nm reference wavelength; the V=20.4 index is a d-line value.
