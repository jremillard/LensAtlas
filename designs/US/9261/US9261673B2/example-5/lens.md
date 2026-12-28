# Miniature camera lens, 7 elements, 8.67 mm, f/2.2

- lens: US9261673B2/example-5
- source: US9261673B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.67
- f_number: 2.2
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 8.67 mm at f/2.2, with a half field of 35.1 degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.768 | 1.225 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 13.787 | 0.006 | air | asphere |
| 3 | infinity | 0.121 | air | stop |
| 4 | 9.112 | 1.131 | 1.6355 / 24 | element 2, asphere |
| 5 | 5.264 | 0.174 | air | asphere |
| 6 | 6.739 | 0.562 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -18.422 | 0.894 | air | asphere |
| 8 | -4.36 | 1.12 | 1.5346 / 56.1 | element 4, asphere |
| 9 | -4.203 | 0.023 | air | asphere |
| 10 | -13.261 | 1.306 | 1.6355 / 24 | element 5, asphere |
| 11 | -11.418 | 0.915 | air | asphere |
| 12 | 9.779 | 1.044 | 1.6355 / 24 | element 6, asphere |
| 13 | 5.107 | 0.545 | air | asphere |
| 14 | 6.05 | 1.172 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 3.667 | 0.68 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.392 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.442E-04 | -4.252E-04 | -5.829E-05 | 7.729E-06 | -7.729E-07 | -2.721E-07 | 2.173E-08 |
| 2 | 0 | 1.225E-02 | -1.77E-02 | 5.696E-03 | -8.952E-04 | 4.534E-05 | 5.387E-06 | -6.549E-07 |
| 4 | 0 | 1.248E-02 | -2.005E-02 | 7.57E-03 | -1.47E-03 | 1.137E-04 | 1.042E-05 | -1.989E-06 |
| 5 | 0 | 4.826E-03 | -1.017E-02 | 2.627E-03 | -3.251E-04 | 9.698E-06 | 1.282E-06 | -3.44E-08 |
| 6 | 0 | 3.529E-03 | -7.102E-03 | 1.423E-03 | -1.676E-04 | 1.021E-05 | 5.379E-07 | -5.165E-09 |
| 7 | 0 | -3.71E-03 | -2.157E-04 | 2.36E-04 | -5.668E-06 | 1.774E-07 | 1.109E-07 | 3.634E-08 |
| 8 | 0 | -3.15E-03 | 1.43E-03 | 1.997E-04 | -3.485E-05 | -3.109E-07 | 2.738E-07 | 1.097E-08 |
| 9 | 0 | -3.571E-03 | 2.703E-04 | -1.163E-05 | 1.381E-06 | -1.482E-06 | -2.457E-08 | 1.603E-08 |
| 10 | 0 | -7.473E-03 | -8.908E-04 | -1.243E-04 | 5.264E-06 | -5.447E-07 | -1.393E-07 | 2.669E-08 |
| 11 | 0 | -3.477E-03 | -4.574E-04 | 1.27E-05 | 7.131E-08 | 1.551E-07 | 2.009E-08 | -1.129E-09 |
| 12 | 0 | -7.052E-03 | 3.262E-05 | 4.109E-06 | 3.024E-07 | 2.279E-09 | -2.325E-10 | -1.801E-11 |
| 13 | 0 | -7.766E-03 | 1.105E-04 | -3.842E-07 | -9.066E-08 | 5.815E-09 | -4.823E-11 | -5.462E-12 |
| 14 | 0 | -1.216E-02 | 3.947E-04 | -1.379E-06 | 3.881E-08 | -3.941E-09 | -4.418E-10 | 1.538E-11 |
| 15 | -3.754 | -6.588E-03 | 3.515E-04 | -1.117E-05 | 1.138E-07 | 1.115E-08 | -5.171E-10 | 6.563E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.67 | mm | 0.0347 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
