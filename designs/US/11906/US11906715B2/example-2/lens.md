# Camera lens, 12 elements, 30.906 mm, f/3.6

- lens: US11906715B2/example-2
- source: US11906715B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.906
- f_number: 3.6
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 4 aspheric surfaces. The focal length is 30.906 mm at f/3.6, with a half field of
42.4 degrees.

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
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.47029 | 1.291 | 1.7537 / 52.63 | element 1, asphere |
| 2 | 15.89522 | 7.97 | air | asphere |
| 3 | -291.95379 | 1.5 | 1.516 / 77.54 | element 2 |
| 4 | 31.93399 | 2.445 | air |  |
| 5 | 42.75743 | 6.506 | 1.82507 / 23.76 | element 3 |
| 6 | 100.97491 | 7.68 | air |  |
| 7 | 38.55662 | 5.135 | 1.58 / 63.82 | element 4 |
| 8 | -65.12036 | 6.102 | air |  |
| 9 | 24.69836 | 1.41 | 1.76081 / 41.68 | element 5 |
| 10 | 12.91696 | 6.711 | 1.62049 / 60.37 | element 6 |
| 11 | 71.38147 | 6.51 | air |  |
| 12 | infinity | 4.056 | air | stop |
| 13 | 32.08293 | 1.5 | 1.88927 / 39.07 | element 7 |
| 14 | 10.85144 | 4.843 | 1.58961 / 66.21 | element 8 |
| 15 | 107.18997 | 4.9 | air |  |
| 16 | -89.90856 | 5 | 1.54955 / 63.09 | element 9, asphere |
| 17 | -20.85723 | 1.237 | air | asphere |
| 18 | -64.08739 | 5.516 | 2 / 19.84 | element 10 |
| 19 | -18.12725 | 1.01 | 1.8 / 25 | element 11 |
| 20 | 69.23273 | 7.83 | air |  |
| 21 | 89.85994 | 3.122 | 1.66118 / 58.44 | element 12 |
| 22 | 901.54915 | 24.875 | air |  |
| 23 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0288468E-05 | -9.4999688E-07 | 1.0087618E-08 | 4.0896001E-11 | 3.7316777E-11 | 2.3147219E-13 | -3.115972E-14 |
| 2 | 0 | -2.5251951E-06 | -1.7502288E-06 | 3.8008839E-08 | 7.6773366E-10 | -3.7247454E-10 | -1.3229091E-11 | -4.488771E-13 |
| 16 | 0 | -2.7724468E-05 | 9.4568703E-07 | -1.158685E-07 | -7.8626675E-08 | 6.2147787E-09 | 1.9094713E-09 | -7.3415852E-11 |
| 17 | 0 | 4.7085228E-08 | -2.73169E-06 | 4.8467173E-07 | -7.6590038E-08 | 3.2996243E-09 | 1.4969822E-10 | 1.1199435E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | -4.1643952E-15 | -1.6848162E-16 | -2.3056204E-17 | 2.4631948E-18 | 7.1204198E-20 | 8.7300955E-21 | -5.4394755E-22 |
| 2 | -5.1085339E-14 | 1.2046523E-14 | -7.0899201E-16 | 4.0890638E-17 | 2.6780382E-18 | -9.504325E-19 | 7.2501252E-20 |
| 16 | -1.6691031E-11 | -1.20117E-12 | 1.9822903E-13 | -2.3701735E-16 | 1.3981547E-16 | -8.1283916E-17 | 3.4758445E-17 |
| 17 | -2.5607321E-13 | -8.8958188E-14 | -4.2686601E-14 | 9.8090849E-16 | 3.0250212E-16 | 1.0082628E-17 | -1.7896603E-19 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | -4.8998053E-23 | 1.66129E-24 | 2.3913314E-26 |
| 2 | -5.5528618E-22 | -1.7085435E-22 | 4.4479295E-24 |
| 16 | -1.06993E-18 | -4.5723232E-19 | 2.8967385E-20 |
| 17 | -9.8619023E-21 | -3.2839404E-20 | 2.1095476E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.906 | mm | 0.124 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
