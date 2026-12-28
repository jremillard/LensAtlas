# Camera lens, 6 elements, 10.4 mm, f/2.16

- lens: US10782505B2/embodiment-11
- source: US10782505B2
- example: Embodiment 11, TABLE-US-00040 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.4
- f_number: 2.16
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
10.4 mm at f/2.16, with a half field of 14.7 degrees.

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
- Half field: 14.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.321 | air | stop |
| 2 | 2.716 | 1.415 | 1.534 / 55.9 | element 1, asphere |
| 3 | 14.367 | 0.09 | air | asphere |
| 4 | 7.62 | 0.461 | 1.53 / 55.8 | element 2, asphere |
| 5 | 13.086 | 0.374 | air | asphere |
| 6 | 9.711 | 0.21 | 1.669 / 19.5 | element 3, asphere |
| 7 | 3.792 | 0.777 | air | asphere |
| 8 | 11.247 | 0.21 | 1.669 / 19.5 | element 4, asphere |
| 9 | 5.59 | 2.22 | air | asphere |
| 10 | 53.897 | 0.798 | 1.656 / 21.3 | element 5, asphere |
| 11 | -4.475 | 0.045 | air | asphere |
| 12 | -14.615 | 0.21 | 1.534 / 55.9 | element 6, asphere |
| 13 | 3.866 | 0.386 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 2.023 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30541 | 3.3735E-04 | 4.0415E-04 | -9.1012E-05 | 3.312E-05 | -3.9586E-06 | 0 | 0 |
| 3 | -1.355 | -4.5316E-03 | 2.3189E-03 | -6.3084E-04 | 6.2404E-05 | -1.0855E-06 | 0 | 0 |
| 4 | 0.55434 | -1.1436E-03 | 2.0996E-03 | -3.5058E-03 | 1.5847E-03 | -3.0644E-04 | 2.2865E-05 | 0 |
| 5 | -40.528 | 5.6208E-03 | -9.1294E-03 | 3.3325E-03 | 3.6745E-05 | -2.1255E-04 | 2.9494E-05 | 0 |
| 6 | -61.72 | -2.7916E-02 | 2.4191E-02 | 5.9429E-03 | -8.968E-03 | 2.5606E-03 | -2.3149E-04 | 0 |
| 7 | -23.703 | 2.0088E-02 | 2.672E-03 | 2.9096E-02 | -1.7707E-02 | 3.0088E-03 | 6.7013E-05 | 0 |
| 8 | 2.6611 | -4.4231E-02 | 4.96E-02 | -6.8524E-03 | -4.3321E-03 | 1.9039E-03 | -2.2628E-04 | 0 |
| 9 | -23.939 | -1.9775E-02 | 3.9137E-02 | -5.5404E-03 | -3.6524E-03 | 1.7586E-03 | -2.3961E-04 | 0 |
| 10 | 50.832 | -1.7932E-02 | 2.9051E-03 | -1.5031E-03 | 6.8085E-04 | -1.7707E-04 | 1.813E-05 | 0 |
| 11 | -1.6046 | -8.7348E-04 | -1.454E-02 | 7.518E-03 | -2.1418E-03 | 3.8114E-04 | -5.7232E-05 | 5.4449E-06 |
| 12 | -8.0953 | -8.3593E-02 | 3.1311E-02 | -1.2127E-02 | 4.611E-03 | -1.2607E-03 | 1.8134E-04 | -9.5809E-06 |
| 13 | -26.636 | -5.566E-02 | 2.4128E-02 | -7.9634E-03 | 1.8023E-03 | -2.6351E-04 | 2.2458E-05 | -8.5264E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.4 | mm | 0.051 | printed | TABLE-US-00040 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.02 | mm | 0.0482 | printed | TABLE-US-00040 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 33.42 | mm | 0.267 | printed | TABLE-US-00040 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.44 | mm | 0.0755 | printed | TABLE-US-00040 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.87 | mm | 0.135 | printed | TABLE-US-00040 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.33 | mm | 0.0506 | printed | TABLE-US-00040 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.7 | mm | 0.051 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
