# Miniature camera lens, 5 elements, 4.46 mm, f/1.11

- lens: US11662557B2/example-1
- source: US11662557B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.46
- f_number: 1.11
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.46 mm at f/1.11, with a half field
of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0723 | 0.8362 | 1.633 / 20.4 | element 1, asphere |
| 2 | 3.7036 | 0.2463 | air | asphere |
| 3 | infinity | 0.1397 | air | stop in the patent, stop |
| 4 | 2.2093 | 0.6501 | 1.633 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.8387 | 0.9485 | air | 4 in the patent, asphere |
| 6 | -200 | 1.0362 | 1.633 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | -5.1806 | 0.5204 | air | 6 in the patent, asphere |
| 8 | -1.1962 | 0.376 | 1.633 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -1.355 | 0.03 | air | 8 in the patent, asphere |
| 10 | 2.0104 | 0.9921 | 1.633 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 1.7329 | 0.705 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3096 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.535 | 1.1168E-03 | 3.374E-04 | 2.844E-04 | -2.1195E-04 | 4.1465E-05 | -3.986E-06 | 0 |
| 2 | -8.9534 | -1.622E-02 | 3.406E-03 | -9.7622E-04 | 1.2158E-04 | -8.2001E-06 | 0 | 0 |
| 4 | -8.6835 | 5.1992E-02 | -5.495E-02 | 3.1673E-02 | -1.6078E-02 | 6.2959E-03 | -1.6593E-03 | 2.6031E-04 |
| 5 | 0.2239 | -1.9097E-02 | -7.1019E-03 | -7.0904E-03 | 7.2856E-03 | -3.6044E-03 | 1.0313E-03 | -1.4852E-04 |
| 6 | -99 | -2.7537E-02 | 8.403E-03 | -2.8585E-02 | 3.0589E-02 | -2.1035E-02 | 8.2694E-03 | -1.6439E-03 |
| 7 | 0 | -2.6367E-02 | 7.0696E-03 | -1.6918E-02 | 1.8043E-02 | -1.1804E-02 | 4.826E-03 | -1.1346E-03 |
| 8 | -1 | 1.5854E-01 | -1.7083E-01 | 1.2763E-01 | -6.4227E-02 | 2.2641E-02 | -5.2112E-03 | 6.977E-04 |
| 9 | -0.9508 | 3.2381E-02 | 1.5469E-02 | -4.2799E-02 | 3.9575E-02 | -1.9875E-02 | 6.1096E-03 | -1.161E-03 |
| 10 | -9.5019 | -6.1501E-03 | -1.5633E-03 | -8.9398E-04 | 7.1611E-04 | -2.1847E-04 | 4.0141E-05 | -4.4438E-06 |
| 11 | -1.2024 | -9.7926E-02 | 5.1276E-02 | -2.3467E-02 | 7.7303E-03 | -1.74E-03 | 2.5951E-04 | -2.4467E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | -1.8368E-05 | 0 |
| 5 | 4.8645E-06 | 6.2952E-07 |
| 6 | 1.2804E-04 | 0 |
| 7 | 1.3809E-04 | -6.7212E-06 |
| 8 | -4.5636E-05 | 9.3328E-07 |
| 9 | 1.25E-04 | -5.7634E-06 |
| 10 | 2.6802E-07 | -6.7271E-09 |
| 11 | 1.3178E-06 | -3.0814E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.46 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.74 | mm | 0.15 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.2 | mm | 0.0896 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.36 | mm | 0.0669 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -200.01 | mm | 1.6 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 50.84 | mm | 0.407 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -196.197): -200.01 vs -196.2; very weak lens,
  sensitive to rounding of radii and index.
- **Doubtful value** `f_element5` (calculated 51.4036): 50.84 vs 51.40; weak thick meniscus, same
  cause.
