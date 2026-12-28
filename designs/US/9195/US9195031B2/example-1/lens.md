# Miniature camera lens, 5 elements, 3.8 mm, f/2.25

- lens: US9195031B2/example-1
- source: US9195031B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.25
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.8 mm at f/2.25, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.235 | air | stop |
| 2 | 1.432 | 0.619 | 1.544 / 55.57 | element 1, asphere |
| 3 | -14.874 | 0.052 | air | asphere |
| 4 | -55.294 | 0.2 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.76 | 0.486 | air | asphere |
| 6 | 56.649 | 0.258 | 1.635 / 23.97 | element 3, asphere |
| 7 | 16.286 | 0.331 | air | asphere |
| 8 | -2.857 | 0.651 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.843 | 0.309 | air | asphere |
| 10 | -8.284 | 0.26 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.158 | 0.26 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.811 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.831 | 2.334E-01 | -1.844E-01 | 1.105E-01 | -1.388E-02 | -6.347E-02 | -1.738E-02 |
| 3 | 0 | -1.858E-02 | 5.007E-02 | -2.637E-01 | 3.515E-01 | -3.106E-01 | 1.012E-01 |
| 4 | -99 | 2.375E-02 | 4.92E-02 | 1.488E-01 | -6.387E-01 | 8.081E-01 | -3.081E-01 |
| 5 | 5.796 | 3.157E-03 | 9.589E-02 | 4.166E-02 | -2.691E-01 | 3.053E-01 | -3.097E-02 |
| 6 | 0 | -2.182E-01 | -1.771E-01 | 3.096E-01 | -1.79E-01 | 1.122E-02 | 0 |
| 7 | -99 | -1.909E-01 | -8.49E-02 | 1.294E-01 | -3.598E-02 | 1.402E-02 | 0 |
| 8 | 2.466 | -4.322E-02 | 7.305E-02 | -1.622E-01 | 2.009E-01 | -9.625E-02 | 1.597E-02 |
| 9 | -3.422 | -1.384E-01 | 1.347E-01 | -8.579E-02 | 4.229E-02 | -1E-02 | 5.431E-04 |
| 10 | 0 | -8.677E-03 | -2.075E-02 | 8.57E-03 | -6.229E-04 | -1.231E-04 | 1.525E-05 |
| 11 | -9.035 | -6.554E-02 | 1.597E-02 | -4.766E-03 | 9.705E-04 | -1.212E-04 | 7.192E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
