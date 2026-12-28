# Camera lens, 10 elements, 6.26 mm, f/5.59

- lens: US12791833B2/example-3
- source: US12791833B2
- example: Example 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 5.59
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 2 aspheric surfaces. The focal length is 6.26 mm at f/5.59, with a half field of
36.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.7561 | 0.9998 | 1.7645 / 49.1 | element 1, asphere |
| 2 | 2.3207 | 1.8517 | air | asphere |
| 3 | -21.5327 | 1.0098 | 1.43875 / 94.66 | element 2 |
| 4 | 8.8335 | 2.7316 | 2.001 / 29.14 | element 3 |
| 5 | -19.5444 | 0.1 | air |  |
| 6 | 6.4997 | 0.9998 | 1.51823 / 58.9 | element 4 |
| 7 | 4.3774 | 0.1682 | air |  |
| 8 | 11.8373 | 1.4966 | 2.001 / 29.14 | element 5 |
| 9 | infinity | 0.0998 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 48.0246 | 2.0085 | 1.7725 / 49.6 | element 6 |
| 12 | -6.5147 | 0.1 | air |  |
| 13 | -27.3917 | 0.7498 | 1.95906 / 17.47 | element 7 |
| 14 | 7.1141 | 0.2484 | air |  |
| 15 | -48.9174 | 2.5882 | 1.6968 / 55.53 | element 8 |
| 16 | -4.0103 | 0.7501 | 1.89286 / 20.36 | element 9 |
| 17 | -7.3993 | 2.5791 | air |  |
| 18 | 12.7892 | 2.5839 | 1.95906 / 17.47 | element 10 |
| 19 | -194.3602 | 1 | air |  |
| 20 | infinity | 1 | 1.51633 / 64.14 |  |
| 21 | infinity | 2.3645 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -4.0012438E-17 | -1.4063586E-03 | 9.2715249E-05 | -2.2715378E-05 | 2.1194175E-06 | 3.6953823E-07 | -7.6548683E-09 |
| 2 | -1 | -2.5721647E-16 | 2.4985704E-03 | -2.4813024E-04 | 1.1655798E-04 | -9.2038915E-06 | -1.4430699E-06 | 5.002634E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.5802761E-09 | 2.0559507E-11 | 1.0147976E-11 | -3.3954051E-14 | -2.3904321E-14 | 2.9702714E-17 | 3.3456716E-17 |
| 2 | 8.9459093E-09 | -1.8789823E-10 | -3.2810252E-11 | 4.3855529E-13 | 7.3935876E-14 | -6.0734311E-16 | -1.0053359E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -9.1638706E-21 | -2.5669637E-20 | -1.6949606E-24 | 8.3162598E-24 |
| 2 | 4.506131E-19 | 7.5719655E-20 | -1.3741597E-22 | -2.4268766E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.02 | mm | 0.0161 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
