# Camera lens, 9 elements, 32.965 mm, f/3.6

- lens: US12817152B2/example-7
- source: US12817152B2
- example: Example 7, TABLE-US-00019 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.965
- f_number: 3.6
- half_field_deg: 39.22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 32.965 mm at f/3.6, with a half field of 39.22
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -473.47809 | 0.735 | 1.7135 / 29.33 | element 1 |
| 2 | 40.52199 | 1.5 | 1.883 / 39.22 | element 2 |
| 3 | 965.9754 | 1.25 | air |  |
| 4 | infinity | 6.13 | air | stop |
| 5 | 17.23046 | 3.402 | 1.883 / 39.22 | element 3 |
| 6 | -89.84092 | 0.635 | 1.64279 / 34.09 | element 4 |
| 7 | 16.66219 | 4.414 | air |  |
| 8 | -8.90819 | 0.675 | 1.80301 / 25.53 | element 5, asphere |
| 9 | -12.4609 | 0.51 | air | asphere |
| 10 | -250.19955 | 7.877 | 1.66439 / 59.46 | element 6 |
| 11 | -15.31979 | 0.1 | air |  |
| 12 | 21.09066 | 2.5 | 1.7645 / 49.1 | element 7, asphere |
| 13 | 19.91608 | 11.226 | air | asphere |
| 14 | -22.48832 | 0.875 | 1.85025 / 30.05 | element 8 |
| 15 | -89.98829 | 0.1 | air |  |
| 16 | 170.30051 | 4.02 | 1.883 / 39.22 | element 9 |
| 17 | -198.91407 | 7.073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 5.4876153E-04 | 1.4268764E-06 | -2.8104553E-08 | 4.9031829E-10 | -2.6659289E-12 | -1.5757015E-15 | 1.4452845E-16 |
| 9 | 0 | 4.5087995E-04 | 5.7842391E-07 | -9.201946E-09 | -1.0791537E-10 | 2.7416215E-13 | 1.2724155E-14 | 8.7941207E-17 |
| 12 | 0 | -1.4412786E-04 | 3.7193169E-07 | 8.4800504E-10 | -6.3579827E-12 | 1.3223662E-15 | 6.6816311E-17 | -1.4637539E-19 |
| 13 | 0 | -1.4452076E-04 | 3.443563E-07 | 6.9124453E-10 | -6.3056204E-12 | 2.7955668E-15 | 7.6555652E-17 | -1.8628217E-19 |

| surface | A18 |
|---|---|
| 8 | 7.1441029E-18 |
| 9 | -1.3495743E-18 |
| 12 | 0 |
| 13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.965 | mm | 0.132 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 7.073 | mm | 0.0283 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
