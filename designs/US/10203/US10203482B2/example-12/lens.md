# Miniature camera lens, 6 elements, 3.87 mm, f/2.25

- lens: US10203482B2/example-12
- source: US10203482B2
- example: Example 12, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.25
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.87 mm at f/2.25, with a half field of 38.7 degrees.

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
| 1 | infinity | -0.255 | air | stop |
| 2 | 1.447 | 0.557 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 6.293 | 0.055 | air | asphere |
| 4 | 5.636 | 0.223 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.454 | 0.241 | air | asphere |
| 6 | 4.045 | 0.362 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 9.717 | 0.355 | air | asphere |
| 8 | -16.823 | 0.32 | 1.6391 / 23.25 | element 4, asphere |
| 9 | 25.711 | 0.184 | air | asphere |
| 10 | 13.452 | 0.489 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.432 | 0.05 | air | asphere |
| 12 | -30.94 | 0.55 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.1 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.606 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.75E-03 | 4.605E-02 | -1.878E-01 | 2.84E-01 | -1.884E-01 | 0 | 0 |
| 3 | 0 | -3.062E-01 | 7.417E-01 | -8.623E-01 | 3.14E-01 | 0 | 0 | 0 |
| 4 | 0 | -4.555E-01 | 1.293E+00 | -1.558E+00 | 7.43E-01 | -4.688E-02 | 0 | 0 |
| 5 | 0 | -2.798E-01 | 8.894E-01 | -1.101E+00 | 7.882E-01 | -2.102E-01 | 0 | 0 |
| 6 | 0 | -2.211E-01 | 2.468E-01 | -3.714E-01 | 5.053E-01 | -2.183E-01 | 0 | 0 |
| 7 | 0 | -1.092E-01 | -5.98E-02 | 1.321E-01 | -1.046E-01 | 7.224E-02 | 0 | 0 |
| 8 | 0 | -9.725E-02 | 3.995E-03 | 4.139E-02 | -1.37E-01 | 1.425E-01 | -5.615E-02 | 0 |
| 9 | 0 | -2.071E-01 | 2.604E-01 | -4.239E-01 | 4.792E-01 | -3.007E-01 | 9.644E-02 | -1.25E-02 |
| 10 | 0 | 2.38E-03 | -2.466E-02 | -2.134E-02 | 7.539E-03 | 0 | 0 | 0 |
| 11 | -10.44 | 9.63E-02 | -2.211E-02 | -1.53E-02 | -6.348E-03 | 1.069E-02 | -3.459E-03 | 3.517E-04 |
| 12 | 0 | -1.463E-01 | 3.796E-02 | 2.201E-02 | -1.33E-02 | 2.525E-03 | -1.657E-04 | -2.983E-07 |
| 13 | -7.726 | -1.178E-01 | 6.783E-02 | -3.208E-02 | 9.922E-03 | -1.867E-03 | 1.919E-04 | -8.158E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.7 deg | 3.14 | mm | 0.0628 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
