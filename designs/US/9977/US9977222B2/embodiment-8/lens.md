# Miniature camera lens, 6 elements, 4 mm, f/2.25

- lens: US9977222B2/embodiment-8
- source: US9977222B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.25
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4 mm at f/2.25, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.284 | air | stop |
| 2 | 1.416 | 0.498 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.133 | 0.142 | air | asphere |
| 4 | 99.152 | 0.23 | 1.639 / 23.3 | element 2, asphere |
| 5 | 3.285 | 0.166 | air | asphere |
| 6 | infinity | 0.025 | air |  |
| 7 | 3.165 | 0.353 | 1.544 / 55.9 | element 3, asphere |
| 8 | 25.541 | 0.269 | air | asphere |
| 9 | -1.878 | 0.346 | 1.639 / 23.3 | element 4, asphere |
| 10 | -2.248 | 0.22 | air | asphere |
| 11 | 2.85 | 0.396 | 1.544 / 55.9 | element 5, asphere |
| 12 | 2.608 | 0.309 | air | asphere |
| 13 | 2.628 | 0.586 | 1.535 / 55.8 | element 6, asphere |
| 14 | 1.631 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.17695 | 9.8756E-04 | -1.5936E-02 | 1.4728E-01 | -5.1869E-01 | 7.1251E-01 | -4.2279E-01 | 0 |
| 3 | 17.512 | -1.1498E-01 | 2.0778E-01 | -4.7627E-01 | 7.1777E-01 | -8.0996E-01 | 3.3622E-01 | 0 |
| 4 | -77.637 | -2.2474E-01 | 7.1535E-01 | -1.0876E+00 | 1.184E+00 | -9.9983E-01 | 4.5929E-01 | 0 |
| 5 | -46.303 | -9.591E-02 | 5.6651E-01 | -8.7163E-01 | 1.2084E+00 | -1.2124E+00 | 6.676E-01 | 0 |
| 7 | -0.72258 | -2.1066E-01 | 8.5208E-02 | -1.5912E-01 | 3.2383E-01 | -5.7054E-01 | 4.6527E-01 | 0 |
| 8 | 33.789 | -8.9908E-03 | -3.3269E-01 | 8.5564E-01 | -1.7581E+00 | 2.1915E+00 | -1.4237E+00 | 4.0592E-01 |
| 9 | -2.1587 | 1.1245E-01 | -3.0923E-01 | 5.4807E-01 | -6.4125E-01 | 5.0357E-01 | -1.7917E-01 | 0 |
| 10 | -3.1745 | 8.0193E-02 | -3.7827E-01 | 7.2234E-01 | -7.9971E-01 | 6.0423E-01 | -2.6526E-01 | 4.7778E-02 |
| 11 | -1.782 | 1.5377E-02 | -2.6266E-01 | 2.421E-01 | -1.1859E-01 | 1.7238E-02 | 5.0242E-03 | -1.2477E-03 |
| 12 | -26.644 | 9.8352E-02 | -2.3128E-01 | 1.8205E-01 | -8.8035E-02 | 2.4477E-02 | -3.4206E-03 | 1.8008E-04 |
| 13 | -0.001506 | -3.3969E-01 | 1.3597E-01 | -3.5395E-02 | 9.1118E-03 | -1.9642E-03 | 2.4173E-04 | -1.2018E-05 |
| 14 | -1.0107 | -2.8929E-01 | 1.4994E-01 | -6.6024E-02 | 2.047E-02 | -3.8702E-03 | 3.9141E-04 | -1.6058E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.15 | mm | 0.0252 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.61 | mm | 0.0529 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -28.05 | mm | 0.224 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -133.13 | mm | 1.07 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.11 | mm | 0.0809 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
