# Wide-angle lens, 7 elements, 2.584 mm, f/1.2

- lens: US10606033B2/table-4
- source: US10606033B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.584
- f_number: 1.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 10 aspheric surfaces. The focal length is 2.584 mm at
f/1.2, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.54233146 | 8.047 | 1.834 / 37.16 | element 1 |
| 2 | 13.03803836 | 8.545 | air |  |
| 3 | -63.14471825 | 2.816 | 1.497 / 81.61 | element 2 |
| 4 | 11.47206375 | 3.122 | air |  |
| 5 | 49.99533973 | 7.11 | 1.661 / 20.4 | element 3, asphere |
| 6 | -57.4026272 | 15.535 | air | asphere |
| 7 | infinity | 0.276 | air | stop |
| 8 | 8.224850411 | 4.835 | 1.565 / 58 | element 4, asphere |
| 9 | -7.681153484 | 0.682 | air | asphere |
| 10 | 18.6012531 | 2.423 | 1.661 / 20.4 | element 5, asphere |
| 11 | 3.320632709 | 1.376 | air | asphere |
| 12 | 8.650237652 | 6.075 | 1.565 / 58 | element 6, asphere |
| 13 | -3.937994762 | 0.05 | air | asphere |
| 14 | 7.919737432 | 1.981 | 1.661 / 20.4 | element 7, asphere |
| 15 | 4.402750994 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.9793388 | 1.600884E-04 | -6.75998E-07 | -1.513934E-09 | 8.856071E-12 |
| 6 | 29.73766 | 7.627411E-05 | -9.003446E-07 | 6.883603E-10 | 2.075482E-11 |
| 8 | -1.282558 | 3.434528E-04 | 4.838355E-06 | -7.241633E-08 | 2.415549E-09 |
| 9 | -10.8251 | 2.131522E-04 | 4.028433E-06 | -2.510669E-07 | 2.063084E-09 |
| 10 | -2.713995 | -1.338022E-03 | -5.10315E-06 | -3.450694E-07 | 1.103283E-09 |
| 11 | -3.089713 | 7.116467E-04 | -4.937205E-05 | 1.099474E-06 | -5.600144E-09 |
| 12 | -8.674479 | 8.630247E-04 | 5.221615E-06 | -6.434929E-07 | 1.153576E-08 |
| 13 | -2.994548 | -7.673225E-05 | -9.294062E-07 | 2.043935E-07 | 9.372014E-10 |
| 14 | -13.84385 | -3.692189E-04 | -5.110795E-05 | -8.617002E-07 | -4.741607E-08 |
| 15 | -7.048734 | -3.735106E-03 | 7.429126E-06 | 1.681013E-06 | -4.2227E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.584 | mm | 0.0103 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.733 | mm | 0.15 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.248 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 41.165 | mm | 0.329 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.874 | mm | 0.063 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.473 | mm | 0.0518 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.784 | mm | 0.0463 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -19.192 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 41.5201), `f_element5` (calculated -6.52722): printed
  element focal length is about 1% off the listed index (high-dispersion n=1.661 element),
  apparently computed at another wavelength.
