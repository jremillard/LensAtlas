# Camera lens, 13 elements, 30.89 mm, f/3.51

- lens: US11906715B2/example-1
- source: US11906715B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.89
- f_number: 3.51
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 30.89 mm at f/3.51, with a half field of
42.1 degrees.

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
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.2588 | 2 | 1.85108 / 40.12 | element 1, asphere |
| 2 | 16.69358 | 8.02 | air | asphere |
| 3 | -66.86544 | 1.07 | 1.497 / 81.59 | element 2 |
| 4 | 66.86544 | 5.45 | air |  |
| 5 | 438.52916 | 3.05 | 1.7847 / 26.29 | element 3 |
| 6 | -99.19269 | 4.69 | air |  |
| 7 | 49.02177 | 5.25 | 1.7859 / 44.21 | element 4 |
| 8 | -89.73855 | 6.19 | air |  |
| 9 | 30.26741 | 1.29 | 1.79952 / 42.25 | element 5 |
| 10 | 13.865 | 6.75 | 1.62299 / 58.16 | element 6 |
| 11 | 179.28363 | 6.56 | air |  |
| 12 | infinity | 5 | air | stop |
| 13 | 38.64477 | 1.5 | 1.95375 / 32.32 | element 7 |
| 14 | 12.429 | 5.99 | 1.497 / 81.59 | element 8 |
| 15 | 348.93176 | 4.67 | air |  |
| 16 | -153.06892 | 4.68 | 1.58135 / 59.38 | element 9, asphere |
| 17 | -18.27655 | 5.22 | air | asphere |
| 18 | -161.76271 | 5.34 | 2.00272 / 19.32 | element 10 |
| 19 | -28.43 | 1.21 | 1.738 / 32.33 | element 11 |
| 20 | 42.00097 | 3.9 | air |  |
| 21 | -67.54157 | 1.02 | 1.94595 / 17.98 | element 12 |
| 22 | -425.65965 | 3.05 | air |  |
| 23 | 125.0308 | 6.5 | 1.56883 / 56.06 | element 13 |
| 24 | -60.39887 | 20.812 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.8886874E-06 | -6.5306725E-07 | 2.0127359E-08 | 1.3907664E-09 | 1.3104211E-11 | -2.3166044E-12 | -1.5905045E-13 |
| 2 | 0 | -1.9266855E-05 | -6.8136315E-07 | -5.1386769E-08 | 1.5435168E-09 | -1.8823117E-10 | 1.2882017E-11 | -5.8433378E-14 |
| 16 | 0 | 1.1426426E-10 | -5.7428082E-06 | -5.197376E-08 | 2.9635184E-07 | -1.8237844E-08 | -9.4716911E-09 | 8.3598439E-10 |
| 17 | 0 | 2.1286361E-05 | -1.1336064E-05 | 3.2648953E-06 | -7.1293049E-07 | 1.0856552E-07 | -4.7133356E-09 | -1.9454358E-09 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | -3.5069163E-15 | -4.01125E-17 | -1.3482658E-18 | 2.3430938E-18 | 7.8738693E-20 | 6.0688836E-21 | -5.842528E-22 |
| 2 | -9.246179E-14 | 1.158616E-14 | -1.3601845E-15 | 2.3396195E-17 | 4.6200395E-18 | -9.16173E-19 | 7.7555717E-20 |
| 16 | 2.1406144E-10 | -2.2603381E-11 | -2.7933578E-12 | 3.2181986E-13 | 2.2872157E-14 | -2.6332566E-15 | -1.0554255E-16 |
| 17 | 3.3012812E-10 | 1.34228E-12 | -3.7812852E-12 | 9.4470544E-14 | 3.1663551E-14 | -1.702131E-15 | -9.4195383E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | -6.8412335E-23 | 4.7409996E-24 | -7.1601272E-26 |
| 2 | -3.5245709E-22 | -1.7353689E-22 | 3.7488999E-24 |
| 16 | 9.1228254E-18 | 6.2511786E-19 | -3.9051285E-20 |
| 17 | 6.028905E-18 | 2.026655E-19 | -1.217978E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.89 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
