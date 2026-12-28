# Wide-angle lens, 6 elements, 1.29 mm, f/2.44

- lens: US11822058B2/example-6
- source: US11822058B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: 2.44
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.29 mm at f/2.44, with a half field of 80
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3506 | 1.544 / 55.93 | element 1, asphere |
| 2 | 0.6955 | 0.3249 | air | asphere |
| 3 | 0.7842 | 0.2473 | 1.639 / 23.52 | element 2, asphere |
| 4 | 0.9233 | 0.3613 | air | asphere |
| 5 | infinity | -0.0096 | air | stop |
| 6 | 3.1524 | 0.4499 | 1.544 / 55.93 | element 3, asphere |
| 7 | -0.9716 | 0.02 | air | asphere |
| 8 | -647.0146 | 0.5273 | 1.535 / 55.69 | element 4, asphere |
| 9 | -0.9393 | 0.1048 | air | asphere |
| 10 | -1.6181 | 0.2676 | 1.661 / 20.37 | element 5, asphere |
| 11 | 4.3741 | 0.1921 | air | asphere |
| 12 | 1.4455 | 0.5043 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.8105 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.0794 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.177001E-02 | -1.377109E-02 | 2.463353E-03 | 1.755343E-05 | -2.926619E-05 | 1.199741E-06 | -4.016891E-07 |
| 2 | -1.124941 | -1.061067E-01 | -7.112523E-01 | 2.340589E+00 | -3.240243E+00 | 9.915731E-01 | 2.331107E+00 | -1.643059E+00 |
| 3 | 0 | -2.80934E-01 | -1.138262E+00 | 2.471141E+00 | -3.312065E+00 | -6.769967E+00 | 1.347531E+01 | -1.462871E+01 |
| 4 | 0 | 7.907837E-01 | -2.930808E+00 | 3.371021E+01 | -7.529146E+00 | -1.016201E+03 | 5.844856E+03 | -1.090793E+04 |
| 6 | 0 | 8.628675E-02 | 4.531063E-01 | -1.549624E+00 | 1.318071E+00 | 3.259185E+01 | -1.281205E+02 | 1.293895E+02 |
| 7 | 0 | 3.617064E-01 | -7.426238E-01 | 1.197321E+00 | -1.859018E+01 | 3.064104E+01 | 1.000284E+02 | -1.772001E+02 |
| 8 | 0 | 3.445906E-01 | -2.568728E-01 | -1.607711E+00 | 2.208234E+00 | -1.400261E+00 | -5.503477E+00 | 1.101734E+01 |
| 9 | 0 | 4.939367E-02 | 9.12014E-01 | -1.414432E-03 | 1.070071E-01 | -2.075639E+00 | -5.730341E+00 | 1.213549E+01 |
| 10 | 2.240324 | 1.243502E-01 | 1.01813E-02 | -1.25278E+00 | 2.646281E+00 | -7.344162E-01 | -2.116262E+00 | 1.564196E+00 |
| 11 | 0 | 5.113671E-02 | -1.565775E-01 | 1.892678E-02 | 9.1501E-02 | 7.749821E-02 | -1.995168E-01 | 7.648004E-02 |
| 12 | 0 | -5.505541E-01 | 3.899083E-01 | -1.994064E-01 | 4.60647E-02 | -2.518405E-02 | 2.307903E-02 | -5.623237E-03 |
| 13 | 0.7177213 | -2.869099E-01 | 2.805043E-02 | 3.603741E-02 | -3.496607E-02 | -1.05066E-03 | 6.838769E-03 | -1.970665E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.0 deg | 1.81 | mm | 0.0362 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
