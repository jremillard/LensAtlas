# Miniature camera lens, 5 elements, 3.75 mm, f/2.8

- lens: US8654242B2/example-2
- source: US8654242B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.8
- half_field_deg: 37.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.75 mm at f/2.8, with a half field of 37.85 degrees.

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
- Half field: 37.846 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.746 | 0.566 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -4.101 | 0.107 | air | asphere |
| 4 | 3.103 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.47 | 0.521 | air | asphere |
| 6 | -6748.984 | 0.864 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.223 | 0.4 | air | asphere |
| 8 | -1.645 | 0.443 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -0.92 | 0.156 | air | asphere |
| 10 | 8.36 | 0.411 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 0.846 | 0.515 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.1117 | -1.8191E-02 | -5.4308E-02 | 3.4677E-02 | -7.3865E-02 | 2.4202E-02 | 5.6543E-03 |
| 3 | 15.396 | -1.9406E-02 | 2.3212E-02 | -6.0179E-02 | 1.4252E-01 | -1.9915E-01 | 1.1852E-01 |
| 4 | -15.2 | -8.851E-02 | 7.8604E-02 | -1.7892E-02 | 8.7562E-03 | -2.3182E-03 | -1.849E-03 |
| 5 | -4.186 | -1.9576E-02 | 4.2524E-02 | -2.0641E-02 | 2.2937E-02 | -1.5231E-02 | 2.9694E-03 |
| 6 | 30 | -6.9152E-03 | -3.1152E-03 | 1.3145E-03 | -2.1262E-03 | 2.0959E-03 | -3.7192E-04 |
| 7 | -2.8868 | -2.5831E-02 | -1.1871E-02 | 3.4459E-03 | -2.0246E-03 | -2.9501E-04 | 4.6201E-04 |
| 8 | -7.3834 | -3.4679E-02 | 2.7118E-02 | -1.345E-02 | -4.6523E-03 | 3.1923E-03 | -5.9057E-04 |
| 9 | -4.8827 | -1.1909E-02 | 2.7798E-02 | -1.0126E-02 | 1.5346E-03 | 9.8706E-05 | -4.0028E-05 |
| 10 | -30.711 | -1.3353E-01 | 3.1976E-02 | 4.5637E-04 | -8.194E-04 | 6.9868E-05 | -3.5054E-07 |
| 11 | -5.997 | -7.0594E-02 | 2.1525E-02 | -4.8949E-03 | 5.1455E-04 | -2.0944E-05 | 4.0703E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.04 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.846 deg | 2.96 | mm | 0.0592 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
