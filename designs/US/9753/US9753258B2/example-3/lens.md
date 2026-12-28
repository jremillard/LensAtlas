# Miniature camera lens, 6 elements, 6.91 mm, f/2.1

- lens: US9753258B2/example-3
- source: US9753258B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.91
- f_number: 2.1
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of seven
optical elements". It has 6 elements and 14 aspheric surfaces. The focal length is 6.91 mm at f/2.1,
with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.419 | air | stop |
| 2 | 3.571 | 0.734 | 1.544 / 55.57 | element 1, asphere |
| 3 | -37.353 | 0.154 | air | asphere |
| 4 | 4.285 | 0.402 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.452 | 0.732 | air | asphere |
| 6 | 15.056 | 1.498 | 1.535 / 55.66 | element 3, asphere |
| 7 | -14.022 | 0.773 | air | asphere |
| 8 | -5.726 | 0.857 | 1.535 / 55.66 | element 4, asphere |
| 9 | -2.04 | 0.03 | air | asphere |
| 10 | -20.353 | 0.712 | 1.614 / 25.58 | element 5, asphere |
| 11 | 32.334 | 0.334 | air | asphere |
| 12 | 20.588 | 0.677 | 1.535 / 55.66 | element 6, asphere |
| 13 | 2.287 | 0.358 | air | asphere |
| 14 | infinity | 0.567 | 1.535 / 55.66 | asphere |
| 15 | infinity | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.575 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.958E-03 | -5.816E-04 | 3.708E-04 | -1.587E-05 | 0 | 0 | 0 |
| 3 | 0 | 3.7E-03 | 1.596E-03 | -3.538E-04 | 3.517E-06 | 0 | 0 | 0 |
| 4 | 0 | -3.5E-02 | 1.217E-02 | -2.793E-03 | 1.444E-04 | 0 | 0 | 0 |
| 5 | 0 | -4.636E-02 | 1.314E-02 | -2.995E-03 | 1.896E-04 | 6.141E-06 | 0 | 0 |
| 6 | 0 | -5.817E-03 | -1.309E-03 | 5.144E-04 | -9.507E-05 | 0 | 0 | 0 |
| 7 | 0 | -5.864E-03 | -2.003E-03 | 3.694E-05 | -1.094E-05 | 0 | 0 | 0 |
| 8 | 0 | -1.111E-03 | 2.132E-03 | -9.943E-04 | 6.648E-05 | 0 | 0 | 0 |
| 9 | -3.083 | -7.152E-04 | 1.46E-03 | -5.202E-04 | 4.827E-05 | 0 | 0 | 0 |
| 10 | 0 | 3.348E-03 | -8.732E-04 | -1.029E-03 | 3.057E-04 | -4.08E-05 | 2.04E-06 | 0 |
| 11 | 0 | 2.307E-03 | -4.339E-03 | 8.988E-04 | -1.13E-04 | 8.784E-06 | -3.87E-07 | 7.464E-09 |
| 12 | 0 | -2.815E-02 | 1.007E-03 | 3.88E-04 | -5.22E-05 | 2.693E-06 | -5.591E-08 | 2.296E-10 |
| 13 | -6.691 | -2.114E-02 | 2.424E-03 | -2.287E-04 | 1.45E-05 | -4.743E-07 | 6.089E-09 | 0 |
| 14 | 0 | -1.536E-03 | 3.785E-05 | 1.059E-07 | 0 | 0 | 0 | 0 |
| 15 | 0 | 1.06E-03 | -4.052E-05 | -1.726E-06 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.91 | mm | 0.0276 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
