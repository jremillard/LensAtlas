# Miniature camera lens, 5 elements, 3.99 mm, f/2.2

- lens: US10534159B2/example-5
- source: US10534159B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.99
- f_number: 2.2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
12 aspheric surfaces. The focal length is 3.99 mm at f/2.2, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2786 | air | stop |
| 2 | 1.3891 | 0.5917 | 1.544 / 55.86 | element 1, asphere |
| 3 | 10.3138 | 0.0518 | air | asphere |
| 4 | -47.4168 | 0.21 | 1.65 / 21.54 | element 2, asphere |
| 5 | 5.0412 | 0.3507 | air | asphere |
| 6 | 9.2925 | 0.2571 | 1.65 / 21.54 | element 3, asphere |
| 7 | 13.553 | 0.258 | air | asphere |
| 8 | -2.2371 | 0.4657 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.7203 | 0.111 | air | asphere |
| 10 | infinity | 0.3339 | 1.65 / 21.54 | asphere |
| 11 | infinity | 0.1951 | air | asphere |
| 12 | 2.7535 | 0.5674 | 1.535 / 55.66 | element 5, asphere |
| 13 | 1.326 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.535 / 55.66 |  |
| 15 | infinity | 0.5006 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.001967214 | -1.230843E-02 | 5.31638E-02 | -2.070441E-01 | 2.846545E-01 | -2.062404E-01 | 0 | 0 |
| 3 | 0 | -1.492996E-01 | 1.755109E-01 | 5.469286E-02 | -4.001771E-01 | 1.660656E-01 | 4.97833E-02 | 0 |
| 4 | 0 | -1.096284E-01 | 4.521449E-01 | -3.273939E-01 | -2.444808E-02 | 7.72721E-02 | 6.390219E-02 | 0 |
| 5 | 9.185831 | -2.076675E-02 | 5.239162E-01 | -1.172253E+00 | 2.191852E+00 | -2.343305E+00 | 1.260009E+00 | 0 |
| 6 | -22.61108 | -2.74972E-01 | 5.317845E-01 | -2.772007E+00 | 7.686206E+00 | -1.253627E+01 | 1.086791E+01 | -3.610737E+00 |
| 7 | 0 | -2.349594E-01 | 4.24061E-01 | -1.63007E+00 | 3.513204E+00 | -4.552804E+00 | 3.247415E+00 | -9.116352E-01 |
| 8 | 1.346033 | -7.577301E-02 | 3.26788E-01 | -4.33079E-01 | 3.252284E-01 | -8.808337E-02 | 3.468094E-03 | -6.150255E-03 |
| 9 | 0.2810815 | -1.05817E-01 | 2.522699E-01 | -3.581994E-01 | 4.200004E-01 | -2.346092E-01 | 5.572865E-02 | -4.097313E-03 |
| 10 | 0 | 9.006051E-02 | -2.875964E-01 | 1.7585E-01 | -4.801363E-02 | 6.79791E-04 | 2.491055E-03 | -2.915291E-04 |
| 11 | 0 | 1.212194E-01 | -2.831611E-01 | 1.998812E-01 | -7.60661E-02 | 1.685584E-02 | -2.094392E-03 | 1.170872E-04 |
| 12 | -0.3290207 | -3.832958E-01 | 2.009147E-01 | -5.709034E-02 | 9.985621E-03 | -1.08504E-03 | 6.795963E-05 | -1.944248E-06 |
| 13 | -6.502101 | -1.596048E-01 | 7.691617E-02 | -2.363937E-02 | 4.445327E-03 | -5.427541E-04 | 4.440794E-05 | -1.850052E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.99 | mm | 0.016 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.24 | mm | 0.0648 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
