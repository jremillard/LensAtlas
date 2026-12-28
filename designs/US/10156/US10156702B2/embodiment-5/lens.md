# Miniature camera lens, 6 elements, 4.35 mm, f/1.75

- lens: US10156702B2/embodiment-5
- source: US10156702B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 1.75
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
4.35 mm at f/1.75, with a half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.469 | air | stop |
| 2 | 1.773 | 0.556 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.633 | 0.098 | air | asphere |
| 4 | 3.988 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.097 | 0.197 | air | asphere |
| 6 | 2.461 | 0.508 | 1.544 / 55.9 | element 3, asphere |
| 7 | 7.555 | 0.459 | air | asphere |
| 8 | 3.892 | 0.32 | 1.639 / 23.5 | element 4, asphere |
| 9 | 4.246 | 0.411 | air | asphere |
| 10 | 3.52 | 0.341 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.011 | 0.328 | air | asphere |
| 12 | 2.401 | 0.578 | 1.535 / 55.8 | element 6, asphere |
| 13 | 1.508 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.74518 | 1.6659E-02 | -8.2422E-04 | 8.8885E-03 | -1.7872E-02 | 1.1945E-02 | -3.1187E-03 | 0 |
| 3 | -15.604 | 2.533E-02 | 2.5218E-02 | -1.2955E-01 | 1.1294E-01 | -2.9185E-02 | -8.7342E-04 | 0 |
| 4 | -2.0537 | -6.871E-02 | 1.344E-01 | -3.1061E-01 | 3.2897E-01 | -1.4994E-01 | 2.4304E-02 | 0 |
| 5 | -2.9128 | -7.8633E-02 | 1.8599E-01 | -3.6763E-01 | 4.2667E-01 | -2.383E-01 | 5.0437E-02 | 0 |
| 6 | 2.9262 | -8.22E-02 | 6.0945E-02 | -1.1277E-01 | 9.4077E-02 | -6.5922E-02 | 3.4548E-02 | -1.229E-02 |
| 7 | -90 | -2.3456E-02 | -8.33E-03 | 3.8825E-02 | -1.1427E-01 | 1.2182E-01 | -6.7011E-02 | 1.4262E-02 |
| 8 | 8.5109 | -1.3583E-01 | 5.3202E-02 | -1.713E-01 | 2.7968E-01 | -3.1242E-01 | 1.8162E-01 | -4.5853E-02 |
| 9 | -6.8732 | -9.5672E-02 | 1.6116E-02 | -1.12E-02 | 1.4659E-03 | -4.4049E-04 | 7.2481E-04 | 0 |
| 10 | -74.631 | 7.1806E-02 | -1.3535E-01 | 5.1718E-02 | -7.527E-03 | -1.4458E-02 | 8.8845E-03 | -1.3463E-03 |
| 11 | -86.416 | 3.1736E-02 | -1.4245E-02 | -2.8399E-02 | 1.9879E-02 | -5.3774E-03 | 6.9493E-04 | -3.6413E-05 |
| 12 | -34.648 | -2.2385E-01 | 1.1422E-01 | -3.1437E-02 | 5.8384E-03 | -7.5702E-04 | 6.178E-05 | -2.3303E-06 |
| 13 | -8.5448 | -1.1918E-01 | 5.8791E-02 | -2.4374E-02 | 6.4571E-03 | -1.0085E-03 | 8.5238E-05 | -2.9981E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.04 | mm | 0.0563 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.49 | mm | 0.0519 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 54.08 | mm | 0.433 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -50.14 | mm | 0.401 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.79 | mm | 0.0783 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
