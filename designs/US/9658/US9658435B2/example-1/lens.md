# Miniature camera lens, 6 elements, 3.02 mm, f/2.4

- lens: US9658435B2/example-1
- source: US9658435B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.4
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.02 mm at f/2.4, with a half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.078 | air | stop |
| 2 | 1.6373 | 0.471 | 1.544 / 55.57 | element 1, asphere |
| 3 | -6.5916 | 0.056 | air | asphere |
| 4 | -24.2309 | 0.268 | 1.584 / 30.13 | element 2, asphere |
| 5 | -53.6765 | 0.061 | air | asphere |
| 6 | -3.8925 | 0.19 | 1.614 / 25.58 | element 3, asphere |
| 7 | 8.4023 | 0.233 | air | asphere |
| 8 | 33.3437 | 0.305 | 1.544 / 55.57 | element 4, asphere |
| 9 | -109.6529 | 0.118 | air | asphere |
| 10 | -6.0759 | 0.383 | 1.544 / 55.57 | element 5, asphere |
| 11 | -0.8843 | 0.176 | air | asphere |
| 12 | 20.4426 | 0.416 | 1.535 / 56.16 | element 6, asphere |
| 13 | 0.8508 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -13.08 | 3.169E-01 | -8.915E-01 | 1.671E+00 | -2.822E+00 | 9.089E-01 | -1.764E-01 |
| 3 | 0 | -2.139E-01 | -2.082E-01 | -8.754E-01 | 3.791E+00 | -8.083E+00 | 6.222E+00 |
| 4 | 0 | -1.102E-01 | -3.151E-01 | 1.503E+00 | -8.996E+00 | 1.967E+01 | -1.542E+01 |
| 5 | 0 | -1.749E-01 | 1.584E-02 | 6.096E-01 | -4.457E+00 | 6.212E+00 | -2.875E+00 |
| 6 | -5.432 | -3.263E-01 | 1.054E-01 | 1.942E+00 | -4.73E+00 | 3.489E+00 | 0 |
| 7 | 99.05 | -8.822E-02 | -2.668E-02 | 7.118E-01 | -6.995E-01 | 2.073E-01 | 0 |
| 8 | 0 | -9.617E-02 | 1.82E-01 | -1.136E+00 | 2.584E+00 | -2.537E+00 | 9.429E-01 |
| 9 | 0 | -2.67E-01 | 5.757E-02 | 1.459E-04 | 6.57E-02 | 0 | 0 |
| 10 | -56.37 | -7.867E-02 | -8.189E-03 | 2.589E-02 | -1.432E-02 | 0 | 0 |
| 11 | -5.227 | -1.397E-01 | 5.071E-01 | -7.648E-01 | 6.22E-01 | -2.259E-01 | 2.236E-02 |
| 12 | 0 | -2.171E-01 | -2.038E-02 | 4.946E-02 | 3.55E-04 | 5.446E-03 | -4.458E-03 |
| 13 | -5.561 | -1.896E-01 | 1.142E-01 | -5.427E-02 | 1.609E-02 | -2.632E-03 | 1.684E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.1 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
