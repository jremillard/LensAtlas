# Camera lens, 6 elements, 10.238 mm, f/1.65

- lens: US12242135B2/table-1
- source: US12242135B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.238
- f_number: 1.65
- half_field_deg: 28.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 6
elements and 4 aspheric surfaces. The focal length is 10.238 mm at f/1.65, with a half field of
28.63 degrees.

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
- Half field: 28.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.92 | 1.55 | 1.776 / 49.6 | element 1 |
| 2 | 22.51 | 1.902 | air |  |
| 3 | -13.228 | 0.6 | 1.582 / 41.5 | element 2, asphere |
| 4 | 6.264 | 3.693 | air | asphere |
| 5 | 12.284 | 4.73 | 1.888 / 40.8 | element 3 |
| 6 | -20.663 | 0.1 | air |  |
| 7 | infinity | 0.76 | air | stop |
| 8 | 9.489 | 3.515 | 1.707 / 48.8 | element 4 |
| 9 | -6.589 | 1.147 | 1.813 / 24.1 | element 5 |
| 10 | 21.003 | 4.187 | air |  |
| 11 | 49.705 | 3.5 | 1.579 / 62 | element 6, asphere |
| 12 | 6433.696 | 0.52 | air | asphere |
| 13 | infinity | 0.4 | 1.519 / 64.2 |  |
| 14 | infinity | 0.562 | air |  |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.5442806 | 2.165512E-04 | 0 | 0 | 0 | 0 |
| 4 | -1.567027 | 5.90281E-04 | 0 | 0 | 0 | 0 |
| 11 | 0 | -1.948717E-03 | -1.404632E-04 | 1.190215E-05 | -1.106931E-06 | 2.610738E-08 |
| 12 | 0 | -8.032534E-04 | -1.053855E-04 | 2.275369E-06 | 4.361826E-09 | -3.299868E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.2379 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 30.6781 | mm | 0.245 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.2172 | mm | 0.0577 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.3027 | mm | 0.0744 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.0497 | mm | 0.0484 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.0578 | mm | 0.0485 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 86.5118 | mm | 0.692 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.63 deg | 5.143 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- Short coefficient rows lose their column positions in the text; they are read as belonging to S11
  and S12, which ray tracing supports.
- Index: the patent calls the index Nd, but 3 of the 7 materials are known glasses or plastics that
  have this index for green light (546 to 555 nm), and none fits the d line. For example, 1.519 is
  the glass or plastic with 1.51680 at the d line. So the line named in the patent is probably
  wrong. It is kept here as printed.
