# Miniature camera lens, 4 elements, 2.86 mm, f/2.75

- lens: US8422146B1/embodiment-3
- source: US8422146B1
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.75
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 2.86 mm at f/2.75, with a half field of 37.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.57105 | 0.387 | 1.544 / 55.9 | element 1, asphere |
| 2 | -76.9231 | 0.027 | air | asphere |
| 3 | infinity | 0.301 | air | stop |
| 4 | -4.9943 | 0.24 | 1.632 / 23.4 | element 2, asphere |
| 5 | 39.2157 | 0.24 | air | asphere |
| 6 | -2.20507 | 0.859 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.64896 | 0.248 | air | asphere |
| 8 | -83.3333 | 0.27 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.84794 | 0.6 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -13.0111 | 4.06171E-01 | -9.61192E-01 | 1.87849E+00 | -3.02284E+00 | 1.71184E+00 | -3.88037E-01 |
| 2 | -30 | -6.3165E-02 | -4.98515E-02 | -9.39096E-01 | 3.21591E+00 | -1.1207E+01 | 1.82626E+01 |
| 4 | -0.00000000000000746425 | -3.87128E-02 | 7.44394E-01 | -9.93265E+00 | 4.16017E+01 | -8.85109E+01 | 7.68544E+01 |
| 5 | -30 | 2.37494E-01 | -6.28758E-01 | 2.20204E+00 | -7.6604E+00 | 1.3242E+01 | -8.59526E+00 |
| 6 | 5.48566 | 1.1457E-01 | 3.5443E-01 | -1.36892E+00 | 5.18103E+00 | -7.99428E+00 | 4.60431E+00 |
| 7 | -3.94928 | -5.36868E-01 | 1.01953E+00 | -1.46947E+00 | 1.27559E+00 | -3.10984E-01 | -6.08606E-02 |
| 8 | -30 | -1.6928E-01 | 4.30468E-02 | 3.94513E-02 | -2.55923E-02 | 5.79002E-03 | -4.88565E-04 |
| 9 | -7.4334 | -1.75538E-01 | 9.02301E-02 | -3.75086E-02 | 9.15496E-03 | -1.12141E-03 | 4.50692E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7 | mm | 0.056 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.54 | mm | 0.0123 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
