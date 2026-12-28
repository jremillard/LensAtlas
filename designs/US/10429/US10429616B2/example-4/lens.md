# Miniature camera lens, 5 elements, 3.92 mm, f/2.08

- lens: US10429616B2/example-4
- source: US10429616B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.08
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.92 mm at f/2.08, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.30501 | air | stop |
| 2 | 1.468 | 0.55834 | 1.544 / 55.86 | element 1, asphere |
| 3 | 3.93602 | 0.10029 | air | asphere |
| 4 | 3.0506 | 0.24 | 1.65 / 21.54 | element 2, asphere |
| 5 | 2 | 0.261 | air | asphere |
| 6 | 5.80615 | 0.48839 | 1.535 / 55.66 | element 3, asphere |
| 7 | -200 | 0.45017 | air | asphere |
| 8 | -3.6002 | 0.5913 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.97127 | 0.05 | air | asphere |
| 10 | -3.96086 | 0.755 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.30408 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.44436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.340983E-03 | -9.074487E-04 | 1.934225E-02 | -3.491802E-03 | 0 | 0 | 0 |
| 3 | 0 | -1.541695E-01 | 2.298893E-01 | -8.550991E-02 | -4.518595E-02 | 0 | 0 | 0 |
| 4 | 0 | -3.193269E-01 | 5.19582E-01 | -3.211624E-01 | 9.594125E-05 | 0 | 0 | 0 |
| 5 | 0 | -2.270911E-01 | 4.368899E-01 | -2.714883E-01 | 7.685172E-02 | 0 | 0 | 0 |
| 6 | 0 | -1.233168E-01 | 1.478043E-02 | 1.40047E-02 | 1.610789E-02 | 1.498791E-02 | 0 | 0 |
| 7 | 0 | -5.874683E-02 | -5.717421E-02 | 4.524631E-02 | -5.570491E-02 | 3.858503E-02 | 0 | 0 |
| 8 | 0 | 5.186728E-02 | -1.079081E-01 | 1.419318E-01 | -1.812094E-01 | 1.355319E-01 | -5.953312E-02 | 1.157691E-02 |
| 9 | -2.399836 | 9.629135E-02 | -1.906765E-01 | 2.144282E-01 | -1.097595E-01 | 2.694781E-02 | -2.843158E-03 | 6.311781E-05 |
| 10 | 0 | -9.538889E-02 | 1.149096E-02 | 2.921532E-02 | -1.343619E-02 | 2.272898E-03 | -1.297585E-04 | -1.446658E-06 |
| 11 | -9.29336 | -8.925838E-02 | 4.363381E-02 | -1.72535E-02 | 4.387023E-03 | -6.917903E-04 | 5.944739E-05 | -2.060227E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.3 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
