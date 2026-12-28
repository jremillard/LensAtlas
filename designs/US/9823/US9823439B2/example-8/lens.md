# Miniature camera lens, 5 elements, 4.008 mm, f/2.09

- lens: US9823439B2/example-8
- source: US9823439B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.008
- f_number: 2.09
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.008 mm at f/2.09, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.307 | air | stop |
| 2 | 1.456 | 0.601 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 6.812 | 0.048 | air | asphere |
| 4 | 14.147 | 0.235 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 3.912 | 0.409 | air | asphere |
| 6 | -45.331 | 0.311 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -17.673 | 0.574 | air | asphere |
| 8 | 65.75 | 0.646 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -2.26 | 0.077 | air | asphere |
| 10 | 5.89 | 0.581 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.174 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.463 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.231 | 4.261E-02 | 3.884E-02 | -8.635E-02 | 8.711E-02 | -4.133E-02 | -2.312E-02 | 0 |
| 3 | 0 | -2.261E-01 | 8.193E-02 | 6.852E-01 | -1.462E+00 | 1.177E+00 | -4.011E-01 | 3.044E-02 |
| 4 | 0 | -2.641E-01 | 3.966E-01 | 3.687E-01 | -1.308E+00 | 1.161E+00 | -2.777E-01 | -6.036E-02 |
| 5 | -7.719 | -4.622E-02 | 3.997E-01 | -8.49E-01 | 2.852E+00 | -6.002E+00 | 6.42E+00 | -2.604E+00 |
| 6 | 0 | -2.387E-01 | 1.647E-01 | -1.077E+00 | 3.646E+00 | -6.366E+00 | 5.553E+00 | -1.805E+00 |
| 7 | 0 | -1.995E-01 | 8.611E-02 | -5.096E-01 | 1.354E+00 | -1.788E+00 | 1.2E+00 | -3.034E-01 |
| 8 | -99 | 1.325E-01 | -1.836E-01 | 6.895E-02 | 6.501E-03 | -2.234E-02 | 8.963E-03 | -1.082E-03 |
| 9 | -7.703 | 3.234E-01 | -3.341E-01 | 1.835E-01 | -6.512E-02 | 1.433E-02 | -1.732E-03 | 8.641E-05 |
| 10 | 0 | -7.733E-02 | -4.928E-02 | 4.321E-02 | -1.258E-02 | 1.807E-03 | -1.275E-04 | 3.435E-06 |
| 11 | -6.449 | -8.862E-02 | 3.034E-02 | -9.764E-03 | 2.056E-03 | -2.335E-04 | 1.158E-05 | -9.661E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.008 | mm | 0.016 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
