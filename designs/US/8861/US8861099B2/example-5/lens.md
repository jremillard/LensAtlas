# Miniature camera lens, 6 elements, 3.88 mm, f/2.4

- lens: US8861099B2/example-5
- source: US8861099B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.4
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.88 mm at f/2.4, with a half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.655 | 0.446 | 1.5346 / 56.2 | element 1, stop, asphere |
| 2 | 46.196 | 0.02 | air | asphere |
| 3 | 3.129 | 0.262 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 1.657 | 0.315 | air | asphere |
| 5 | -523.041 | 0.396 | 1.5438 / 55.8 | element 3, asphere |
| 6 | -6.32 | 0.494 | air | asphere |
| 7 | -2.145 | 0.729 | 1.5438 / 55.8 | element 4, asphere |
| 8 | -0.898 | 0.038 | air | asphere |
| 9 | -2.17 | 0.329 | 1.6355 / 23.9 | element 5, asphere |
| 10 | -2.779 | 0.092 | air | asphere |
| 11 | 7.749 | 0.514 | 1.5346 / 56.2 | element 6, asphere |
| 12 | 1.096 | 0.5 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.5336 | 1.656E-02 | 6.433E-03 | 1.373E-02 | 1.355E-03 |
| 2 | 0 | -8.518E-03 | 5.823E-02 | -6.831E-03 | -1.486E-02 |
| 3 | -9.815 | -5.808E-02 | 1.144E-01 | -2.665E-02 | -4.342E-02 |
| 4 | 1.423 | -1.371E-01 | 4.496E-02 | 4.462E-02 | -7.843E-02 |
| 5 | 0 | -4.419E-02 | -2.949E-02 | 1.409E-03 | 7.812E-02 |
| 6 | 1.284 | -3.032E-02 | 2.719E-02 | -5.502E-02 | 5.765E-02 |
| 7 | -1.532 | -2.683E-03 | 5.644E-03 | 4.117E-03 | 1.675E-03 |
| 8 | -1.164 | 1.251E-01 | -9.504E-02 | 4.694E-02 | -8.551E-03 |
| 9 | 0.1668 | -2.86E-02 | 1.693E-02 | -3.905E-03 | -1.162E-03 |
| 10 | -0.1574 | -8.418E-03 | 2.701E-04 | 4.522E-04 | 2.969E-04 |
| 11 | -1573 | -4.054E-02 | 6.479E-03 | 2.626E-04 | -7.078E-05 |
| 12 | -8.511 | -3.726E-02 | 8.19E-03 | -1.343E-03 | 6.621E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
