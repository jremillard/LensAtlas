# Wide-angle lens, 7 elements, 1.91 mm, f/1.859

- lens: US12436368B2/table-1
- source: US12436368B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 1.859
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 12 aspheric surfaces. The focal length is 1.91 mm at f/1.86, with a half field of
95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.063 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.5 | 2.083 | air |  |
| 3 | -9.876 | 0.8 | 1.539 / 56 | element 2, asphere |
| 4 | 3.938 | 0.989 | air | asphere |
| 5 | -13.51 | 1.78 | 1.677 / 28.2 | element 3, asphere |
| 6 | -4.027 | 0.664 | air | asphere |
| 7 | infinity | 0.279 | air | stop |
| 8 | -5.688 | 1.666 | 1.539 / 56 | element 4, asphere |
| 9 | -3.078 | 0.11 | air | asphere |
| 10 | 4.221 | 1.889 | 1.537 / 56.1 | element 5, asphere |
| 11 | -3.758 | 0.18 | air | asphere |
| 12 | -4.133 | 0.8 | 1.668 / 20.4 | element 6, asphere |
| 13 | 4.966 | 0.654 | air | asphere |
| 14 | 4.666 | 2.036 | 1.539 / 56 | element 7, asphere |
| 15 | -6.594 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.739E-02 | -2.832E-03 | 2.053E-04 | -5.396E-06 |
| 4 | 0 | 3.028E-02 | 1.705E-05 | 8.705E-06 | -8.959E-05 |
| 5 | 0 | 3.757E-03 | 1.055E-03 | -6.701E-05 | -7.083E-05 |
| 6 | 0 | 1.285E-02 | -6.083E-04 | -1.339E-04 | 5.373E-06 |
| 8 | 0 | 1.846E-02 | -6.337E-03 | 7.892E-04 | -1.422E-04 |
| 9 | 0 | 1.228E-03 | -3.674E-04 | -2.963E-05 | 0 |
| 10 | 0 | -6.676E-03 | 7.2E-04 | 7.777E-05 | -1.018E-05 |
| 11 | 0 | -1.132E-02 | 7.159E-03 | -1.457E-03 | 1.005E-04 |
| 12 | 0 | -5.399E-03 | 3.918E-03 | -9.861E-04 | 4.242E-05 |
| 13 | 0 | 4.555E-03 | -2.389E-03 | 4.816E-04 | -3.977E-05 |
| 14 | -0.8762 | -2.806E-03 | 1.854E-04 | 1.04E-05 | -3.741E-06 |
| 15 | -10.3 | -3.32E-03 | 8.473E-04 | -6.446E-05 | -7.61E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.624 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.12 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.877 | mm | 0.063 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.171 | mm | 0.0814 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.036 | mm | 0.0323 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.262 | mm | 0.0261 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.412 | mm | 0.0433 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.272 | mm | 0.00909 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 3 of the 7 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
