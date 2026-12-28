# Camera lens, 4 elements, 13.49 mm, f/2.55

- lens: US12730281B2/embodiment-2
- source: US12730281B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.49
- f_number: 2.55
- half_field_deg: 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 13.49 mm at f/2.55, with a half field of 16.6 degrees.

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
- Half field: 16.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.527 | air | stop |
| 2 | 5.2683 | 1.284 | 1.806 / 40.7 | element 1, asphere |
| 3 | -10.885 | 0.284 | air | asphere |
| 4 | -16.4537 | 0.3 | 1.587 / 28.3 | element 2, asphere |
| 5 | 5.8103 | 0.03 | air | asphere |
| 6 | 4.5998 | 0.3 | 1.669 / 19.5 | element 3, asphere |
| 7 | 3.0624 | 0.786 | air | asphere |
| 8 | -10.2918 | 0.336 | 1.544 / 56 | element 4, asphere |
| 9 | -7.4591 | -0.02 | air | asphere |
| 10 | infinity | 0.3 | air |  |
| 11 | infinity | 13.54 | 1.603 / 60.6 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.462 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.94901 | 1.0000037E-03 | -5.2683894E-05 | -5.358538E-05 | -2.1599944E-06 | 4.0524932E-06 | -6.8314988E-07 | 3.7725917E-08 |
| 3 | 3.64126 | 1.0359189E-02 | -4.7317847E-03 | 1.6470842E-03 | -3.4816739E-04 | 4.4519129E-05 | -3.2751717E-06 | 1.1216001E-07 |
| 4 | -85.0808 | 3.4756916E-02 | -4.0860619E-02 | 2.9411527E-02 | -1.2969369E-02 | 3.7735439E-03 | -7.3361875E-04 | 9.1251133E-05 |
| 5 | 0 | 8.3761026E-02 | -1.8862353E-01 | 2.0554632E-01 | -1.2793526E-01 | 4.8674384E-02 | -1.1432186E-02 | 1.565669E-03 |
| 6 | 0 | 4.4169779E-02 | -1.4138589E-01 | 1.7699427E-01 | -1.2216928E-01 | 5.0635179E-02 | -1.2967731E-02 | 2.0180446E-03 |
| 7 | -0.85091 | -7.3846313E-03 | -1.1731983E-02 | 3.2125449E-02 | -3.2426262E-02 | 1.7525979E-02 | -5.5893087E-03 | 1.0747945E-03 |
| 8 | -98.451 | -5.9581728E-03 | 2.2104767E-03 | 4.2841271E-03 | -5.2519118E-03 | 2.8475004E-03 | -8.6491068E-04 | 1.484999E-04 |
| 9 | -14.697 | 1.6529366E-03 | -2.0878077E-03 | 5.915485E-03 | -6.05731E-03 | 3.5549038E-03 | -1.2743196E-03 | 2.7556887E-04 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | -6.5091117E-06 | 2.0094446E-07 | 0 |
| 5 | -1.000272E-04 | -4.7650004E-07 | 2.8310346E-07 |
| 6 | -1.7525787E-04 | 6.509932E-06 | 0 |
| 7 | -1.1618442E-04 | 5.4213406E-06 | 0 |
| 8 | -1.2410187E-05 | 2.6307596E-07 | 0 |
| 9 | -3.3043465E-05 | 1.663193E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.49 | mm | 0.054 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.57 | mm | 0.0366 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.28 | mm | 0.0582 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.86 | mm | 0.119 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 47.82 | mm | 0.383 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
