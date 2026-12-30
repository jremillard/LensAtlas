# Wide-angle lens, 7 elements, 1.909 mm, f/1.85

- lens: US12436368B2/table-3
- source: US12436368B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.909
- f_number: 1.85
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 12 aspheric surfaces. The focal length is 1.909 mm at f/1.85, with a half field
of 95 degrees.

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
| 1 | 11.785 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.5 | 2.098 | air |  |
| 3 | -10.495 | 0.8 | 1.539 / 56 | element 2, asphere |
| 4 | 3.774 | 1.004 | air | asphere |
| 5 | -13.599 | 1.506 | 1.751 / 24.8 | element 3, asphere |
| 6 | -4.807 | 0.778 | air | asphere |
| 7 | infinity | 0.245 | air | stop |
| 8 | -7.357 | 1.788 | 1.539 / 56 | element 4, asphere |
| 9 | -3.076 | 0.11 | air | asphere |
| 10 | 4.247 | 1.913 | 1.537 / 56.1 | element 5, asphere |
| 11 | -3.815 | 0.18 | air | asphere |
| 12 | -4.038 | 0.8 | 1.668 / 20.4 | element 6, asphere |
| 13 | 5.141 | 0.601 | air | asphere |
| 14 | 4.78 | 2.081 | 1.539 / 56 | element 7, asphere |
| 15 | -6.131 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.706E-02 | -2.689E-03 | 1.891E-04 | -4.686E-06 |
| 4 | 0 | 3.017E-02 | -3.241E-04 | 5.084E-04 | -2.01E-04 |
| 5 | 0 | 5.072E-03 | 1.332E-03 | -1.641E-04 | -9.119E-05 |
| 6 | 0 | 1.205E-02 | 2.749E-04 | -4.299E-04 | 2.965E-05 |
| 8 | 0 | 1.67E-02 | -4.957E-03 | 4.041E-04 | -1.049E-04 |
| 9 | 0 | 8.562E-04 | -7.523E-05 | -8.744E-05 | 0 |
| 10 | 0 | -6.579E-03 | 5.735E-04 | 7.225E-05 | -5.93E-06 |
| 11 | 0 | -1.326E-02 | 8.382E-03 | -1.726E-03 | 1.2E-04 |
| 12 | 0 | -7.668E-03 | 5.976E-03 | -1.56E-03 | 9.371E-05 |
| 13 | 0 | 3.565E-03 | -1.681E-03 | 2.111E-04 | -1.299E-05 |
| 14 | -0.7237 | -2.606E-03 | 2.82E-04 | -1.405E-05 | -2.104E-06 |
| 15 | -15.41 | -5.91E-03 | 1.481E-03 | -1.341E-04 | 2.281E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.909 | mm | 0.00764 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.698 | mm | 0.0536 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.051 | mm | 0.0404 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.223 | mm | 0.0738 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.556 | mm | 0.0684 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.081 | mm | 0.0326 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.271 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.34 | mm | 0.0427 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.296 | mm | 0.00918 | printed | TABLE-US-00003 or the text next to it |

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
