# Miniature camera lens, 7 elements, 8.04 mm, f/1.8

- lens: US9448386B2/example-1
- source: US9448386B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.04
- f_number: 1.8
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 8.04 mm at f/1.8, with a half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.533 | 1.315 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 32.14 | 0.067 | air | stop, asphere |
| 3 | 9.059 | 0.365 | 1.6355 / 24 | element 2, asphere |
| 4 | 4.42 | 0.076 | air | asphere |
| 5 | 5.948 | 0.701 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 18.226 | 1.016 | air | asphere |
| 7 | -3.745 | 0.33 | 1.6355 / 24 | element 4, asphere |
| 8 | -4.94 | 0.101 | air | asphere |
| 9 | 30.217 | 1.053 | 1.6355 / 24 | element 5, asphere |
| 10 | 20.289 | 0.394 | air | asphere |
| 11 | 4.406 | 1.095 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 5.672 | 0.698 | air | asphere |
| 13 | 7.325 | 1.425 | 1.6355 / 24 | element 7, asphere |
| 14 | 3.753 | 0.44 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.83E-03 | 1.363E-04 | -1.227E-04 | 2.595E-07 | -2.79E-07 | -8.28E-08 | 8.141E-09 |
| 2 | 0 | 1.28E-02 | -1.457E-02 | 5.183E-03 | -9.113E-04 | 5.259E-05 | 5.804E-06 | -7.418E-07 |
| 3 | 0 | 1.459E-02 | -2.057E-02 | 7.412E-03 | -1.296E-03 | 9.735E-05 | 1.62E-06 | -5.796E-07 |
| 4 | 0 | 5.572E-03 | -1.275E-02 | 3.429E-03 | -3.506E-04 | 1.621E-06 | -4.572E-07 | 1.498E-07 |
| 5 | 0 | 5.066E-03 | -3.926E-03 | 1.347E-03 | -1.231E-04 | -2.627E-07 | 9.933E-07 | -4.663E-08 |
| 6 | 0 | -3.072E-03 | 7.384E-04 | 9.673E-04 | -3.384E-04 | 2.739E-05 | 5.139E-06 | -9.157E-07 |
| 7 | 0 | -1.163E-02 | 1.853E-03 | -8.807E-07 | -2.749E-05 | -1.385E-05 | 1.477E-06 | 3.064E-07 |
| 8 | 0 | -1.143E-02 | 2.318E-03 | 5.775E-06 | 7.657E-06 | -8.628E-07 | -1.81E-06 | 6.733E-07 |
| 9 | 0 | -5.674E-03 | -6.296E-04 | 4.171E-05 | -8.677E-06 | -3.752E-07 | 8.901E-08 | -2.474E-08 |
| 10 | 0 | -6.851E-03 | -1.387E-04 | 5.738E-05 | -3.989E-06 | 2.015E-07 | -1.889E-09 | -1.03E-09 |
| 11 | 0 | -1.075E-02 | -1.82E-05 | 2.366E-06 | 5.268E-07 | -4.773E-09 | 4.042E-10 | -9.365E-11 |
| 12 | 0 | -5.711E-03 | -3.528E-04 | 3.504E-05 | -1.708E-06 | 3.413E-08 | 1.354E-10 | -1.309E-11 |
| 13 | 0 | -2.086E-02 | 1.367E-03 | -3.316E-05 | -2.029E-08 | 5.364E-09 | 2.437E-11 | 2.91E-12 |
| 14 | -6.723 | -8.556E-03 | 4.592E-04 | -1.667E-05 | 2.942E-07 | 1.15E-08 | -6.75E-10 | 8.82E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.04 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
