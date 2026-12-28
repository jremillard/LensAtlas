# Miniature camera lens, 7 elements, 8.42 mm, f/1.65

- lens: US12724243B2/embodiment-1
- source: US12724243B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.42
- f_number: 1.65
- half_field_deg: 42.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens and lens assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 8.42 mm at
f/1.65, with a half field of 42.12 degrees.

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
- Half field: 42.125 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.113 | air | stop in the patent, stop |
| 2 | 3.415 | 1.405 | 1.4959 / 81.65 | 1 in the patent, element 1, asphere |
| 3 | 9.648 | 0.339 | air | 2 in the patent, asphere |
| 4 | 9.027 | 0.336 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 7.362 | 0.55 | air | 4 in the patent, asphere |
| 6 | 31.316 | 0.353 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 14.641 | 0.091 | air | 6 in the patent, asphere |
| 8 | 17.371 | 0.819 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -108.741 | 0.839 | air | 8 in the patent, asphere |
| 10 | -8.185 | 0.609 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 31.147 | 0.018 | air | 10 in the patent, asphere |
| 12 | 2.454 | 0.847 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 7.802 | 1.097 | air | 12 in the patent, asphere |
| 14 | 4.896 | 0.695 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 2.354 | 1.128 | air | 14 in the patent, asphere |
| 16 | infinity | 0.31 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.672 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0016661 | 2.9448E-03 | -6.7107E-03 | 7.2031E-03 | -4.4399E-03 | 1.6547E-03 | -3.7992E-04 | 5.245E-05 |
| 3 | -0.38723 | -7.5598E-04 | -6.1868E-03 | 6.3383E-03 | -3.922E-03 | 1.5283E-03 | -3.7467E-04 | 5.5844E-05 |
| 4 | -0.3347 | -5.4136E-03 | -4.1865E-03 | 5.1857E-03 | -2.9977E-03 | 1.1334E-03 | -2.6614E-04 | 3.6364E-05 |
| 5 | 0.2189 | -1.2547E-03 | -8.6291E-03 | 1.2935E-02 | -1.0516E-02 | 5.4694E-03 | -1.7917E-03 | 3.5838E-04 |
| 6 | 4.0598 | -5.394E-03 | 3.9616E-06 | -2.9569E-03 | 2.2434E-03 | -9.6394E-04 | 2.3414E-04 | -2.7932E-05 |
| 7 | -1.3465 | -1.4923E-03 | 5.0306E-05 | -9.2893E-03 | 9.7435E-03 | -5.2524E-03 | 1.6657E-03 | -3.114E-04 |
| 8 | 2.538 | 2.6011E-03 | -1.1267E-02 | 4.7118E-03 | -6.0644E-04 | -3.3853E-04 | 1.9408E-04 | -4.3536E-05 |
| 9 | 999.29 | -1.2036E-03 | -2.9147E-03 | -5.3425E-04 | 8.5348E-04 | -3.5472E-04 | 7.8796E-05 | -9.8278E-06 |
| 10 | -1.2296 | 2.6209E-02 | -1.1349E-02 | 6.4518E-04 | 2.3318E-03 | -1.5321E-03 | 4.5932E-04 | -5.8155E-05 |
| 11 | -1.1311 | -3.3073E-02 | -4.961E-04 | 6.5172E-03 | -3.6588E-03 | 1.1243E-03 | -2.2043E-04 | 2.8258E-05 |
| 12 | -6.3361 | 4.8879E-03 | -5.3507E-03 | 1.7039E-03 | -5.2519E-04 | 1.15E-04 | -1.6379E-05 | 1.4757E-06 |
| 13 | -0.45729 | 3.1954E-02 | -1.3715E-02 | 2.8996E-03 | -4.3372E-04 | 4.6373E-05 | -3.1841E-06 | 7.1361E-08 |
| 14 | -0.98032 | -5.9039E-02 | 1.0295E-02 | -1.2381E-03 | 8.8635E-05 | -3.5566E-07 | -6.5153E-07 | 7.4722E-08 |
| 15 | -0.99908 | -6.9075E-02 | 1.6451E-02 | -3.4017E-03 | 5.5547E-04 | -6.9006E-05 | 6.3898E-06 | -4.3583E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | -3.993E-06 | 1.2874E-07 | 0 | 0 | 0 | 0 | 0 |
| 3 | -4.6141E-06 | 1.6189E-07 | 0 | 0 | 0 | 0 | 0 |
| 4 | -2.5284E-06 | 6.3534E-08 | 0 | 0 | 0 | 0 | 0 |
| 5 | -4.0105E-05 | 1.9346E-06 | 0 | 0 | 0 | 0 | 0 |
| 6 | 6.8988E-07 | 1.0496E-07 | 0 | 0 | 0 | 0 | 0 |
| 7 | 3.1724E-05 | -1.354E-06 | 0 | 0 | 0 | 0 | 0 |
| 8 | 4.6718E-06 | -1.955E-07 | 0 | 0 | 0 | 0 | 0 |
| 9 | 6.2574E-07 | -1.504E-08 | 0 | 0 | 0 | 0 | 0 |
| 10 | -5.6954E-06 | 3.6198E-06 | -6.7957E-07 | 7.139E-08 | -4.4638E-09 | 1.5564E-10 | -2.3377E-12 |
| 11 | -2.2849E-06 | 9.9743E-08 | -3.2829E-10 | -2.1154E-10 | 1.1263E-11 | -2.5144E-13 | 2.1032E-15 |
| 12 | -7.9845E-08 | 2.1953E-09 | -5.5233E-12 | -1.0887E-12 | 4.7415E-15 | 8.0028E-16 | -1.3245E-17 |
| 13 | 1.1284E-08 | -1.4823E-09 | 9.2105E-11 | -3.4813E-12 | 8.151E-14 | -1.0932E-15 | 6.4501E-18 |
| 14 | -4.67E-09 | 1.8905E-10 | -5.1264E-12 | 9.1385E-14 | -9.996E-16 | 5.6897E-18 | -1.0269E-20 |
| 15 | 2.1748E-08 | -7.8814E-10 | 2.046E-11 | -3.7028E-13 | 4.4347E-15 | -3.1589E-17 | 1.0135E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.42 | mm | 0.0337 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.89 | mm | 0.0791 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -64.29 | mm | 0.514 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -41.01 | mm | 0.328 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.49 | mm | 0.22 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.33 | mm | 0.0906 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.33 | mm | 0.0506 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.34 | mm | 0.0747 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.125 deg | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -64.8212), `f_element3` (calculated -41.3905): the
  printed focal length of this high-dispersion element fits about 550 nm (which the patent calls the
  d line); the table's indices are d-line values.
- **Doubtful value** `ih` (no ray gets through): rows and coefficients match the tables and the
  traced chief ray grows toward the printed image height, but the ray fails a few degrees short of
  full field (stop taken as the S1 row in front of lens 1), so the value could not be checked.
