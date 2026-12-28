# Miniature camera lens, 5 elements, 7.64 mm, f/3

- lens: US10948690B2/embodiment-7
- source: US10948690B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.64
- f_number: 3
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 7.64 mm at f/3, with a half field of 18.5 degrees.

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
- Half field: 18.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.411 | air | stop |
| 2 | 1.881 | 0.927 | 1.534 / 55.9 | element 1, asphere |
| 3 | -2.208 | 0.055 | air | asphere |
| 4 | -1.811 | 1.076 | 1.582 / 30.2 | element 2, asphere |
| 5 | -4.498 | 0.043 | air | asphere |
| 6 | -14.504 | 0.325 | 1.544 / 56 | element 3, asphere |
| 7 | 2.393 | 0.092 | air | asphere |
| 8 | infinity | 0.173 | air |  |
| 9 | 2.416 | 0.2 | 1.544 / 56 | element 4, asphere |
| 10 | 2.434 | 1.725 | air | asphere |
| 11 | -2.476 | 1.499 | 1.582 / 30.2 | element 5, asphere |
| 12 | -3.734 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.26703 | -1.8397E-03 | 8.9577E-03 | -2.917E-02 | 3.8796E-02 | -3.1809E-02 | 1.3124E-02 | -2.4234E-03 |
| 3 | -8.2051 | 1.2524E-01 | -2.3512E-01 | 3.0711E-01 | -2.8076E-01 | 1.6807E-01 | -5.7763E-02 | 8.2464E-03 |
| 4 | -1.979 | 2.5127E-01 | -3.8323E-01 | 4.9791E-01 | -4.5835E-01 | 2.7903E-01 | -9.6939E-02 | 1.4227E-02 |
| 5 | 0.29909 | 4.7469E-01 | -1.3402E+00 | 3.6125E+00 | -6.2619E+00 | 6.7662E+00 | -3.9887E+00 | 9.5442E-01 |
| 6 | 27.437 | 2.9098E-01 | -1.0749E+00 | 3.5393E+00 | -6.7277E+00 | 7.7131E+00 | -4.7814E+00 | 1.231E+00 |
| 7 | -37.909 | -6.2142E-02 | -1.6845E-01 | 1.1291E+00 | -2.9455E+00 | 3.8953E+00 | -2.714E+00 | 8.2262E-01 |
| 9 | -47.936 | -1.8819E-01 | -8.1138E-01 | 2.6547E+00 | -4.8899E+00 | 4.888E+00 | -2.4724E+00 | 5.0028E-01 |
| 10 | -41.452 | -2.0788E-02 | -6.662E-01 | 2.0391E+00 | -3.4746E+00 | 3.5787E+00 | -1.9703E+00 | 4.4506E-01 |
| 11 | -5.7475 | -8.0997E-02 | 6.9136E-02 | -8.7642E-02 | 9.6219E-02 | -7.1315E-02 | 3.4939E-02 | -1.0757E-02 |
| 12 | -0.59619 | -6.1145E-02 | 4.7068E-02 | -3.4494E-02 | 1.9086E-02 | -7.2901E-03 | 1.8568E-03 | -2.9975E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 1.8797E-03 | -1.4229E-04 |
| 12 | 2.7714E-05 | -1.1152E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.64 | mm | 0.0306 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.07 | mm | 0.0166 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.11 | mm | 0.0489 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.75 | mm | 0.03 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 121.47 | mm | 0.972 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.45 | mm | 0.18 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
