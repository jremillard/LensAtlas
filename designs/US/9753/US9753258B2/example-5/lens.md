# Miniature camera lens, 6 elements, 6.69 mm, f/1.6

- lens: US9753258B2/example-5
- source: US9753258B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.69
- f_number: 1.6
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of seven
optical elements". It has 6 elements and 14 aspheric surfaces. The focal length is 6.69 mm at f/1.6,
with a half field of 36.8 degrees.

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
| 1 | infinity | -0.705 | air | stop |
| 2 | 3.371 | 1.078 | 1.544 / 55.57 | element 1, asphere |
| 3 | -75.533 | 0.03 | air | asphere |
| 4 | 3.456 | 0.32 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.196 | 0.771 | air | asphere |
| 6 | -99 | 0.569 | 1.535 / 55.66 | element 3, asphere |
| 7 | -8.417 | 0.04 | air | asphere |
| 8 | infinity | 0.819 | 1.535 / 55.66 | asphere |
| 9 | infinity | 0.774 | air | asphere |
| 10 | -8.939 | 0.685 | 1.544 / 55.57 | element 4, asphere |
| 11 | -2.547 | 0.03 | air | asphere |
| 12 | -14.314 | 1.1 | 1.614 / 25.58 | element 5, asphere |
| 13 | 97.15 | 0.542 | air | asphere |
| 14 | -95.113 | 0.665 | 1.535 / 55.66 | element 6, asphere |
| 15 | 2.894 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.336E-03 | -8.379E-04 | 2.847E-04 | -2.347E-05 | 0 | 0 | 0 |
| 3 | 0 | 3.922E-03 | 6.055E-04 | -1.077E-04 | -1.347E-05 | 0 | 0 | 0 |
| 4 | 0 | -4.066E-02 | 1.182E-02 | -2.344E-03 | 1.522E-04 | 0 | 0 | 0 |
| 5 | 0 | -5.007E-02 | 1.22E-02 | -2.84E-03 | 3.027E-04 | -2.78E-05 | 0 | 0 |
| 6 | 0 | 3.85E-03 | -2.941E-03 | 4.507E-04 | -3.684E-05 | 0 | 0 | 0 |
| 7 | 0 | -6.592E-03 | -1.328E-03 | 2.404E-04 | 4.153E-05 | 0 | 0 | 0 |
| 8 | 0 | -1.903E-02 | 2.583E-04 | 3.395E-04 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.356E-02 | -7.28E-04 | -7.937E-05 | 0 | 0 | 0 | 0 |
| 10 | 0 | -6.595E-03 | 3.611E-03 | -1.015E-03 | 6.086E-05 | 0 | 0 | 0 |
| 11 | -2.634 | 2.351E-03 | 1.843E-03 | -5.42E-04 | 4.163E-05 | 0 | 0 | 0 |
| 12 | 0 | 6.077E-03 | -4.099E-04 | -1.069E-03 | 3.083E-04 | -3.964E-05 | 1.923E-06 | 0 |
| 13 | 0 | 5.341E-03 | -4.102E-03 | 8.805E-04 | -1.138E-04 | 8.852E-06 | -3.821E-07 | 7.067E-09 |
| 14 | 0 | -2.575E-02 | 1.012E-03 | 3.855E-04 | -5.203E-05 | 2.681E-06 | -5.83E-08 | 3.629E-10 |
| 15 | -7.005 | -1.918E-02 | 2.539E-03 | -2.415E-04 | 1.447E-05 | -4.7E-07 | 6.261E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.69 | mm | 0.0268 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
