# Camera lens, 21 elements, 72.044 mm, f/2.91

- lens: US12800891B2/table-7
- source: US12800891B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.044
- f_number: 2.91
- half_field_deg: 16.51
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 21
elements and 4 aspheric surfaces. The focal length is 72.044 mm at f/2.91, with a half field of
16.51 degrees.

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
- Half field: 16.5054 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.3859 | 1.5 | 1.8061 / 33.27 | element 1 |
| 2 | 87.9098 | 7 | 1.437 / 95.1 | element 2 |
| 3 | -19712.1002 | 0.2 | air |  |
| 4 | 88.8134 | 6.6136 | 1.497 / 81.61 | element 3 |
| 5 | 1742.4292 | 2.9924 | air |  |
| 6 | 80.2347 | 3.8385 | 1.8061 / 33.27 | element 4 |
| 7 | -299.2285 | 0.2 | air |  |
| 8 | -1602.0549 | 1.1 | 1.7725 / 49.6 | element 5 |
| 9 | 31.8602 | 4.7478 | air |  |
| 10 | -244.3384 | 1 | 1.618 / 63.39 | element 6 |
| 11 | 100.035 | 0.2 | air |  |
| 12 | 46.2756 | 3.3797 | 1.84666 / 23.78 | element 7 |
| 13 | 150.3166 | 7.329 | air |  |
| 14 | -44.2237 | 0.9 | 1.8707 / 40.73 | element 8 |
| 15 | -211.5283 | 27.6167 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 39.6505 | 4.5135 | 1.72916 / 54.67 | element 9 |
| 18 | 129.0097 | 0.2 | air |  |
| 19 | 33.518 | 4.8373 | 1.497 / 81.61 | element 10 |
| 20 | 104.6825 | 1.2695 | air |  |
| 21 | 40.328 | 1.2 | 1.8707 / 40.73 | element 11 |
| 22 | 17.7268 | 10.8384 | 1.618 / 63.39 | element 12 |
| 23 | -52.1009 | 1.2 | 1.92119 / 23.96 | element 13 |
| 24 | 70.7502 | 4.3238 | air |  |
| 25 | -107.9119 | 3.0681 | 1.91082 / 35.25 | element 14 |
| 26 | -34.5861 | 0.8 | 1.6968 / 55.46 | element 15 |
| 27 | 71.1489 | 0.5 | air |  |
| 28 | 30.8183 | 4.8708 | 1.85108 / 40.12 | element 16, asphere |
| 29 | -108.9359 | 3.2329 | air | asphere |
| 30 | 371.2133 | 3.2535 | 1.92286 / 20.88 | element 17 |
| 31 | -37.0546 | 0.8 | 1.834 / 37.34 | element 18 |
| 32 | 26.9939 | 12.4026 | air |  |
| 33 | 49.3332 | 5.2127 | 1.61772 / 49.81 | element 19 |
| 34 | -70.0042 | 3.2154 | air |  |
| 35 | infinity | 1.6 | 1.58313 / 59.38 | element 20, asphere |
| 36 | 65.2278 | 6.6156 | air | asphere |
| 37 | -24.1077 | 1.3 | 1.92286 / 20.88 | element 21 |
| 38 | -34.8422 | 23.628 | air |  |
| 39 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 40 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | 0.5351 | -9.88774E-06 | -2.81003E-09 | 7.79768E-12 | -4.31679E-14 |
| 29 | 0 | 5.3193E-06 | -2.83356E-09 | 1.59763E-11 | -4.15133E-14 |
| 35 | 0 | 1.81838E-05 | -4.20016E-08 | 2.38986E-10 | -1.92096E-13 |
| 36 | 0 | 1.39207E-05 | -3.93743E-08 | 1.9198E-10 | 4.2623E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.0441 | mm | 0.288 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.5054 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
