# Camera lens, 21 elements, 72.066 mm, f/2.91

- lens: US12800891B2/table-1
- source: US12800891B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.066
- f_number: 2.91
- half_field_deg: 16.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 21
elements and 5 aspheric surfaces. The focal length is 72.066 mm at f/2.91, with a half field of
16.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.3157 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.5198 | 1.5 | 1.8061 / 33.27 | element 1 |
| 2 | 83.6531 | 7.1965 | 1.497 / 81.61 | element 2 |
| 3 | -1844.7834 | 0.2 | air |  |
| 4 | 73.3988 | 6.9834 | 1.437 / 95.1 | element 3 |
| 5 | 461.0825 | 2.0014 | air |  |
| 6 | 47.5905 | 4.6723 | 1.85883 / 30 | element 4 |
| 7 | 579.8823 | 0.7769 | air |  |
| 8 | 195.9849 | 1.2 | 1.755 / 52.32 | element 5 |
| 9 | 23.4952 | 5.8813 | air |  |
| 10 | 952.5687 | 1 | 1.72916 / 54.67 | element 6 |
| 11 | 54.2303 | 0.2 | air |  |
| 12 | 33.1087 | 3.6676 | 1.84666 / 23.78 | element 7 |
| 13 | 92.4947 | 3.7917 | air |  |
| 14 | -42.622 | 1 | 2.00069 / 25.46 | element 8 |
| 15 | -206.1433 | 27.1298 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 38.511 | 4.9076 | 1.7433 / 49.22 | element 9 |
| 18 | 745.9337 | 0.9873 | air |  |
| 19 | 44.9383 | 1 | 2.00069 / 25.46 | element 10 |
| 20 | 20.7729 | 6.9899 | 1.59282 / 68.62 | element 11 |
| 21 | 320.7119 | 3.1443 | air |  |
| 22 | -110.539 | 0.9 | 1.61266 / 44.46 | element 12 |
| 23 | 26.197 | 3.2065 | 1.85451 / 25.15 | element 13 |
| 24 | 46.4599 | 1.35 | air |  |
| 25 | 43.7334 | 8.0145 | 1.59282 / 68.62 | element 14 |
| 26 | -23.4024 | 1.1 | 1.8707 / 40.73 | element 15 |
| 27 | 876.6337 | 1.5574 | air |  |
| 28 | 68.9746 | 4.7794 | 1.85108 / 40.12 | element 16, asphere |
| 29 | -46.2047 | 5.1074 | air | asphere |
| 30 | 1529.6006 | 2.3821 | 1.92286 / 20.88 | element 17 |
| 31 | -77.7371 | 0.8 | 1.72916 / 54.67 | element 18 |
| 32 | 31.7386 | 14.5385 | air |  |
| 33 | 107.0583 | 4.9111 | 1.58313 / 59.46 | element 19, asphere |
| 34 | -62.381 | 15.4427 | air | asphere |
| 35 | -22 | 0.2 | 1.5361 / 41.21 | element 20, asphere |
| 36 | -24.0197 | 1.7 | 1.90366 / 31.31 | element 21 |
| 37 | -49.68 | 17.2805 | air |  |
| 38 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 39 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | 0 | -6.97969E-06 | -2.19527E-09 | 1.07027E-11 | -4.77707E-14 |
| 29 | 0 | 2.77578E-07 | -6.55276E-09 | 9.34354E-12 | -4.50201E-14 |
| 33 | 0 | 7.58265E-06 | -7.72695E-09 | 8.97112E-11 | -1.49928E-13 |
| 34 | 0 | 4.65516E-06 | -1.27998E-08 | 1.10482E-10 | -2.0207E-13 |
| 35 | 0 | 1.14513E-05 | 1.2741E-09 | 6.82309E-11 | -1.12878E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.0664 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.3157 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
