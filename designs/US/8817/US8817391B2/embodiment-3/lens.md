# Miniature camera lens, 4 elements, 3.03 mm, f/2.65

- lens: US8817391B2/embodiment-3
- source: US8817391B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: 2.65
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical system". It has 4
elements and 8 aspheric surfaces. The focal length is 3.03 mm at f/2.65, with a half field of 36.8
degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.121 | air | stop |
| 2 | 1.374 | 0.405 | 1.544 / 55.9 | element 1, asphere |
| 3 | 82.293 | 0.109 | air | asphere |
| 4 | 9.054 | 0.275 | 1.633 / 23.4 | element 2, asphere |
| 5 | 1.948 | 0.32 | air | asphere |
| 6 | -18.275 | 1.018 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.74 | 0.112 | air | asphere |
| 8 | -10.272 | 0.3 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.889 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18173 | -5.8036E-03 | 1.901E-02 | 2.1847E-02 | 3.008E-02 | -1.022E-01 | 4.2552E-02 | -6.1981E-02 |
| 3 | 100 | 2.5381E-02 | 3.7905E-02 | 2.6858E-02 | 3.5112E-02 | -2.3503E-01 | 4.978E-02 | 8.2075E-01 |
| 4 | -23.391 | -2.5509E-02 | 0 | -2.3157E-02 | 0 | 4.9293E-02 | 0 | 5.0942E-02 |
| 5 | 1.5483 | 8.4516E-03 | 0 | -4.1096E-03 | 0 | -2.1311E-02 | 0 | 9.7674E-02 |
| 6 | 100 | 1.6012E-03 | 0 | 2.5125E-02 | 0 | 5.7102E-02 | 0 | -1.5662E-01 |
| 7 | -4.1135 | -1.9311E-01 | 0 | 1.3261E-01 | 0 | -9.2975E-02 | 0 | 4.9956E-02 |
| 8 | -1 | -1.9397E-01 | 0 | -2.9642E-02 | 0 | 1.1613E-01 | 0 | -9.6448E-02 |
| 9 | -7.8911 | -1.692E-01 | 0 | 9.5521E-02 | 0 | -4.5552E-02 | 0 | 1.4459E-02 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 5.0844E-02 | 6.4363E-01 | 6.0112E-02 | 6.0392E-01 | 1.087E-01 | -2.8605E+00 |
| 3 | 8.4017E-02 | -4.4193E-01 | 1.3544E-01 | -1.1346E-01 | 1.6629E-01 | -1.2852E+00 |
| 4 | 0 | 2.4687E-01 | 0 | -8.807E-02 | 0 | -5.84E-01 |
| 5 | 0 | 7.948E-03 | 0 | -6.4252E-03 | 0 | -7.6596E-02 |
| 6 | 0 | 2.6052E-01 | 0 | -1.51E-01 | 0 | 2.1984E-02 |
| 7 | 0 | 1.9202E-02 | 0 | -1.3641E-02 | 0 | 3.3764E-03 |
| 8 | 0 | 4.7145E-02 | 0 | -9.8911E-03 | 0 | 3.4815E-04 |
| 9 | 0 | -3.4865E-03 | 0 | 6.9322E-04 | 0 | -8.2036E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.98 | mm | 0.0318 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.51 | mm | 0.0121 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms, object
  distance.
- The spaces are those for an object at infinity; for an object at 100 mm the patent gives surface 3
  thickness 0.174 mm and f = 3.01 mm.
