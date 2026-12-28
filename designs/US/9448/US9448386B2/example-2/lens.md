# Miniature camera lens, 7 elements, 7.94 mm, f/1.8

- lens: US9448386B2/example-2
- source: US9448386B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.94
- f_number: 1.8
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.94 mm at f/1.8, with a half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.557 | 1.235 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 32.077 | 0.08 | air | stop, asphere |
| 3 | 9.575 | 0.371 | 1.6355 / 24 | element 2, asphere |
| 4 | 4.489 | 0.077 | air | asphere |
| 5 | 6.066 | 0.648 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 17.517 | 0.976 | air | asphere |
| 7 | -3.765 | 0.507 | 1.6355 / 24 | element 4, asphere |
| 8 | -4.237 | 0.047 | air | asphere |
| 9 | 33.893 | 0.818 | 1.6355 / 24 | element 5, asphere |
| 10 | 22.281 | 1.062 | air | asphere |
| 11 | 4.498 | 1.09 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 5.358 | 0.679 | air | asphere |
| 13 | 6.805 | 1.03 | 1.6355 / 24 | element 7, asphere |
| 14 | 3.68 | 0.44 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.726E-03 | 1.683E-04 | -1.209E-04 | -4.321E-08 | -4.405E-07 | -1.069E-07 | 8.333E-09 |
| 2 | 0 | 1.292E-02 | -1.457E-02 | 5.182E-03 | -9.118E-04 | 5.248E-05 | 5.791E-06 | -7.38E-07 |
| 3 | 0 | 1.456E-02 | -2.055E-02 | 7.42E-03 | -1.295E-03 | 9.758E-05 | 1.604E-06 | -6.025E-07 |
| 4 | 0 | 5.582E-03 | -1.276E-02 | 3.429E-03 | -3.507E-04 | 1.532E-06 | -4.954E-07 | 1.375E-07 |
| 5 | 0 | 4.583E-03 | -3.932E-03 | 1.338E-03 | -1.251E-04 | -5.2E-07 | 9.596E-07 | -4.592E-08 |
| 6 | 0 | -3.136E-03 | 7.503E-04 | 9.754E-04 | -3.388E-04 | 2.684E-05 | 4.994E-06 | -9.459E-07 |
| 7 | 0 | -1.232E-02 | 1.82E-03 | 3.482E-06 | -2.652E-05 | -1.373E-05 | 1.425E-06 | 2.744E-07 |
| 8 | 0 | -1.064E-02 | 2.321E-03 | -3.718E-06 | 5.205E-06 | -1.569E-06 | -1.971E-06 | 6.443E-07 |
| 9 | 0 | -8.793E-03 | -6.347E-04 | 8.162E-05 | -7.303E-06 | -6.511E-07 | 1.035E-08 | -4.041E-08 |
| 10 | 0 | -9.201E-03 | -2.143E-05 | 5.445E-05 | -4.648E-06 | 1.527E-07 | -5.252E-09 | -1.42E-09 |
| 11 | 0 | -9.386E-03 | -3.833E-05 | -1.706E-06 | 4.515E-07 | -2.894E-09 | 6.35E-10 | -7.863E-11 |
| 12 | 0 | -5.857E-03 | -3.841E-04 | 3.712E-05 | -1.617E-06 | 3.448E-08 | 1.94E-11 | -2.053E-11 |
| 13 | 0 | -2.058E-02 | 1.357E-03 | -3.344E-05 | -2.4E-08 | 5.287E-09 | 2.116E-11 | 2.673E-12 |
| 14 | -7.024 | -7.543E-03 | 4.526E-04 | -1.72E-05 | 2.88E-07 | 1.156E-08 | -6.712E-10 | 8.883E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.94 | mm | 0.0318 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
