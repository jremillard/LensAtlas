# Camera lens, 11 elements, 29.251 mm, f/2.9

- lens: US12474551B2/example-6
- source: US12474551B2
- example: Example 6, TABLE-US-00021 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.251
- f_number: 2.9
- half_field_deg: 25.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 6 aspheric surfaces. The focal length is 29.251 mm at f/2.9, with a half field of
25.73 degrees.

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
- Half field: 25.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.65563 | 1 | 1.51633 / 64.06 | element 1, asphere |
| 2 | 8.94853 | 2.633 | air | asphere |
| 3 | -25.65871 | 0.81 | 1.56888 / 62.96 | element 2 |
| 4 | -95.23897 | 0.5 | air |  |
| 5 | 25.62963 | 2.092 | 1.963 / 24.11 | element 3 |
| 6 | -262.05142 | 2.26 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 91.28771 | 3.395 | 1.497 / 81.54 | element 4 |
| 9 | -15.15289 | 2.789 | air |  |
| 10 | -10.00099 | 1 | 1.76182 / 26.52 | element 5 |
| 11 | 32.25006 | 4.496 | 1.53775 / 74.7 | element 6 |
| 12 | -18.10424 | 0.955 | air |  |
| 13 | 43.48898 | 5.168 | 1.6935 / 53.18 | element 7, asphere |
| 14 | -13.99085 | 2 | air | asphere |
| 15 | 116.56839 | 1.941 | 1.98613 / 16.48 | element 8 |
| 16 | -51.78595 | 0.501 | air |  |
| 17 | -55.9932 | 1.688 | 1.53172 / 48.85 | element 9 |
| 18 | -30.04819 | 0.85 | 1.95375 / 32.32 | element 10 |
| 19 | 16.59192 | 13.13 | air |  |
| 20 | -1096.52108 | 4.922 | 1.58313 / 59.38 | element 11, asphere |
| 21 | -27.93668 | 16.409 | air | asphere |
| 22 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.078 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.5721666E-05 | 0 | -4.4782599E-06 | 0 | 5.8683211E-08 | 0 | 2.6091019E-09 |
| 2 | 0 | -2.3772998E-05 | 0 | -5.4614146E-06 | 0 | -4.3860468E-08 | 0 | 1.0885434E-08 |
| 13 | 0 | -2.7424663E-05 | 0 | -6.1746262E-08 | 0 | 2.9791638E-09 | 0 | -5.7675988E-11 |
| 14 | 0 | 5.1745374E-05 | 0 | -2.4984173E-08 | 0 | 2.1310461E-09 | 0 | -4.165935E-11 |
| 20 | 0 | 2.0455267E-05 | 5.3107426E-07 | 7.8950982E-08 | -8.5116085E-09 | 2.8338325E-10 | 1.4660928E-11 | -6.0191945E-13 |
| 21 | 0 | 1.302699E-05 | 2.1150546E-06 | -8.5152482E-08 | -1.1211141E-08 | 8.7783067E-10 | 3.2300887E-11 | 1.3058032E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.176718E-10 | 0 | 1.629588E-12 | 0 | -6.9679115E-15 | 0 |
| 2 | 0 | -4.3971042E-10 | 0 | 7.2655228E-12 | 0 | -4.4889624E-14 | 0 |
| 13 | 0 | 5.0174857E-14 | 0 | 8.6868361E-15 | 0 | -6.9305614E-17 | 0 |
| 14 | 0 | 2.4840486E-13 | 0 | 3.3050971E-15 | 0 | -3.6176482E-17 | 0 |
| 20 | -6.3063602E-14 | 3.7470555E-15 | -4.1136064E-16 | -1.2186689E-16 | -3.3380469E-18 | 1.3120292E-19 | 3.4609237E-20 |
| 21 | -1.8476174E-13 | -1.0328949E-14 | -1.6089639E-15 | -2.2880847E-17 | -2.3576898E-18 | 8.50418E-19 | 1.1330521E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 |
| 20 | 6.4513986E-21 | 7.7468012E-22 | -7.5394013E-23 |
| 21 | 1.5810451E-21 | 2.06778E-22 | -1.8348151E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.251 | mm | 0.117 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.73 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
