# Camera lens, 12 elements, 35.642 mm, f/2.89

- lens: US10996445B2/example-4
- source: US10996445B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.642
- f_number: 2.89
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 4 aspheric surfaces. The focal length is 35.642 mm at f/2.89, with a half field of
39.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.175 | 2.4 | 1.95906 / 17.47 | element 1 |
| 2 | 22.90474 | 6.08 | air |  |
| 3 | 231.31623 | 2.4 | 1.497 / 81.54 | element 2 |
| 4 | 28.75249 | 2.5 | air |  |
| 5 | 44.35642 | 4.38 | 1.72903 / 54.04 | element 3, asphere |
| 6 | 100.97491 | 6.8 | air | asphere |
| 7 | 50.93158 | 6.75 | 2.00272 / 19.32 | element 4 |
| 8 | -2018.33962 | 3.68 | air |  |
| 9 | -108.54215 | 3.16 | 1.51601 / 52 | element 5 |
| 10 | 28.04288 | 5.4 | 1.79359 / 48.64 | element 6 |
| 11 | -98.5473 | 4.74 | air |  |
| 12 | infinity | 9.3 | air | stop |
| 13 | -22.2349 | 2.4 | 1.82404 / 23.8 | element 7 |
| 14 | 49.35168 | 6.01 | 1.66849 / 58.08 | element 8 |
| 15 | -34.99728 | 0.3 | air |  |
| 16 | 79.28733 | 8.5 | 1.85399 / 37.89 | element 9, asphere |
| 17 | -31.63396 | 1.89 | air | asphere |
| 18 | -80.98494 | 3.03 | 1.91149 / 36.85 | element 10 |
| 19 | 46.44778 | 8.91 | 1.497 / 81.54 | element 11 |
| 20 | -39.69266 | 2.401 | 1.51601 / 64.38 | element 12 |
| 21 | -91.70699 | 34.781 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 5.3401552E-06 | 3.4823209E-09 | 3.345931E-09 | 2.8880452E-10 | -4.0610236E-11 | -3.0639617E-12 | -8.5449711E-14 |
| 6 | 0 | -1.6434892E-06 | 6.8440705E-07 | -5.883412E-08 | 9.8004507E-10 | 4.730292E-12 | -3.2483883E-13 | -2.3236705E-13 |
| 16 | 0 | -2.4649576E-06 | -1.6863079E-07 | 1.3063035E-09 | 3.6563517E-09 | -1.9601357E-10 | -9.6544084E-12 | 9.1451802E-13 |
| 17 | 0 | 1.193298E-05 | -1.3454293E-06 | 1.8550949E-07 | -8.730726E-09 | -3.6318575E-10 | 5.8428152E-11 | -1.2477178E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 5 | 3.2670451E-15 | -1.824633E-16 | 5.3310882E-17 | 2.2140009E-19 | -1.7422626E-19 | 2.8449625E-20 | -1.2085832E-21 |
| 6 | -4.6186349E-15 | -2.8223096E-16 | 8.4943904E-17 | 1.0854733E-18 | -2.0770999E-20 | -5.3538616E-21 | 6.8416807E-22 |
| 16 | 8.9903231E-15 | -3.23317E-16 | -2.7500892E-17 | -1.932188E-18 | 6.1443995E-20 | 1.2218962E-20 | -7.9736015E-22 |
| 17 | -8.9637154E-14 | 3.3589664E-15 | -1.4240688E-17 | 9.8939011E-18 | -2.4790639E-20 | -1.4729644E-20 | -7.5690734E-22 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 5 | -2.8987972E-23 | -9.449025E-25 | 8.1812865E-26 |
| 6 | -4.7323047E-23 | -3.5259595E-24 | 1.3875132E-25 |
| 16 | -3.3927899E-23 | -6.1458408E-25 | 2.0088576E-25 |
| 17 | -1.0874565E-23 | -3.5862672E-24 | 3.2275209E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.642 | mm | 0.143 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 34.781 | mm | 0.139 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
