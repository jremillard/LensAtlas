# Miniature camera lens, 5 elements, 2.87 mm, f/2.18

- lens: US8717688B2/embodiment-5
- source: US8717688B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.18
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.87 mm at f/2.18, with a half field
of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.123 | air | stop |
| 2 | 1.462 | 0.557 | 1.543 / 56.5 | element 1, asphere |
| 3 | -23.03 | 0.241 | air | asphere |
| 4 | -1.042 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.247 | 0.081 | air | asphere |
| 6 | 2.371 | 0.361 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.343 | 0.39 | air | asphere |
| 8 | -0.942 | 0.376 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.862 | 0.281 | air | asphere |
| 10 | 1.925 | 0.408 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.846 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.6705 | 1.1182E-02 | 1.8833E-01 | -1.2956E+00 | 3.0336E+00 | -4.0854E+00 | 1.3267E+00 |
| 3 | -1 | -1.6797E-01 | -2.9849E-01 | 3.2084E-01 | -1.4132E+00 | 2.1945E+00 | -1.1185E+00 |
| 4 | -2.3155 | 7.049E-02 | 6.348E-02 | -8.063E-01 | 9.6818E-01 | 7.3399E-01 | -7.7139E-01 |
| 5 | -4.8356 | 2.8689E-02 | 5.6755E-01 | -8.6484E-01 | -2.4468E-01 | 1.7484E+00 | -1.2317E+00 |
| 6 | -22.126 | -1.8564E-01 | 4.344E-01 | -1.7314E+00 | 4.2004E+00 | -7.1276E+00 | 4.1872E+00 |
| 7 | -19.772 | -9.3947E-02 | -3.5266E-01 | 1.2034E+00 | -1.8855E+00 | 9.7116E-01 | 6.7162E-02 |
| 8 | -1.2247 | 4.0203E-03 | -3.9768E-01 | 5.2237E-01 | 9.5966E-01 | -1.4857E+00 | 5.1118E-01 |
| 9 | -3.4296 | -3.6426E-01 | 5.5745E-01 | -9.6248E-01 | 1.3938E+00 | -9.0335E-01 | 2.0358E-01 |
| 10 | -33.419 | -1.7746E-01 | -5.9797E-04 | 9.1457E-02 | -8.8856E-02 | 3.4944E-02 | -4.704E-03 |
| 11 | -5.415 | -1.6571E-01 | 1.3102E-01 | -8.3312E-02 | 3.2004E-02 | -7.1817E-03 | 6.9932E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.28 | mm | 0.0262 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.02 | mm | 0.0562 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.26 | mm | 0.0261 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
