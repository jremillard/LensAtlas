# Miniature camera lens, 5 elements, 4.575 mm, f/2.04

- lens: US9417432B2/example-4
- source: US9417432B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.575
- f_number: 2.04
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.575 mm at f/2.04, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop |
| 2 | 1.9 | 0.71 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 30.266 | 0.063 | air | asphere |
| 4 | 5.194 | 0.2 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 2.218 | 0.532 | air | asphere |
| 6 | 17.178 | 0.729 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -27.434 | 0.606 | air | asphere |
| 8 | 64.334 | 0.658 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -1.994 | 0.471 | air | asphere |
| 10 | -10.384 | 0.5 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.628 | 0.32 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.557 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.933E-03 | 9.998E-03 | -1.509E-02 | 1.595E-02 | -6.014E-03 | 0 | 0 |
| 3 | 0 | -9.289E-02 | 2.24E-01 | -2.319E-01 | 1.151E-01 | -2.569E-02 | 0 | 0 |
| 4 | 0 | -2.18E-01 | 4.126E-01 | -4.042E-01 | 1.9E-01 | -3.645E-02 | 0 | 0 |
| 5 | 0 | -1.453E-01 | 2.603E-01 | -2.298E-01 | 1.038E-01 | -1.473E-02 | 0 | 0 |
| 6 | 0 | -4.943E-02 | -9.577E-03 | 2.753E-02 | -2.147E-02 | 6.679E-03 | 0 | 0 |
| 7 | 0 | -3.596E-02 | -3.545E-02 | 3.221E-02 | -1.469E-02 | 2.891E-03 | 0 | 0 |
| 8 | 0 | 4.952E-02 | -4.551E-02 | 1.558E-02 | -3.504E-03 | 3.413E-04 | 0 | 0 |
| 9 | -4.171 | 8.619E-02 | -5.598E-02 | 1.869E-02 | -3.226E-03 | 2.747E-04 | -9.097E-06 | 0 |
| 10 | 0 | -5.205E-02 | -1.866E-02 | 1.6E-02 | -3.837E-03 | 4.479E-04 | -2.627E-05 | 6.217E-07 |
| 11 | -6.111 | -5.693E-02 | 1.596E-02 | -3.333E-03 | 4.805E-04 | -4.723E-05 | 2.674E-06 | -6.203E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.575 | mm | 0.0183 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.9 deg | 3.744 | mm | 0.0749 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
