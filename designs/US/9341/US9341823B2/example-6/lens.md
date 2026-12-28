# Miniature camera lens, 5 elements, 2.925 mm, f/2.44

- lens: US9341823B2/example-6
- source: US9341823B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.925
- f_number: 2.44
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.925 mm at f/2.44, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 0.999 | 0.447 | 1.544 / 55.57 | element 1, asphere |
| 3 | 30.714 | 0.04 | air | asphere |
| 4 | -6.554 | 0.21 | 1.639 / 23.25 | element 2, asphere |
| 5 | 5.101 | 0.317 | air | asphere |
| 6 | -7.995 | 0.25 | 1.535 / 55.66 | element 3, asphere |
| 7 | -12.724 | 0.26 | air | asphere |
| 8 | -2.62 | 0.31 | 1.639 / 23.25 | element 4, asphere |
| 9 | -4.159 | 0.053 | air | asphere |
| 10 | 1.137 | 0.534 | 1.535 / 55.66 | element 5, asphere |
| 11 | 0.971 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.586E-02 | 2.632E-01 | -1.776E+00 | 3.751E+00 | -3.968E+00 | -4.355E+00 | 0 |
| 3 | 0 | -1.468E-02 | -2.013E+00 | 1.207E+01 | -4.162E+01 | 6.01E+01 | -2.533E+01 | 0 |
| 4 | -375.5 | 8.236E-02 | -1.193E+00 | 1.106E+01 | -4.155E+01 | 6.387E+01 | -2.31E+01 | 0 |
| 5 | 62.97 | 2.014E-01 | 8.272E-01 | -3.188E+00 | 1.229E+01 | -3.111E+01 | 3.811E+01 | 0 |
| 6 | 0 | -2.249E-01 | -6.967E-02 | -1.043E+01 | 7.812E+01 | -2.544E+02 | 3.999E+02 | -2.538E+02 |
| 7 | 0 | 2.354E-01 | -2.464E+00 | 3.428E+00 | 5.669E+00 | -2.508E+01 | 3.182E+01 | -1.415E+01 |
| 8 | -2.945 | 1.493E+00 | -5.26E+00 | 1.06E+01 | -1.628E+01 | 1.683E+01 | -1.03E+01 | 2.745E+00 |
| 9 | 4.49 | 8.28E-01 | -2.046E+00 | 2.379E+00 | -1.758E+00 | 7.894E-01 | -1.799E-01 | 1.284E-02 |
| 10 | -3.224 | -6.694E-01 | 4.487E-01 | -1.86E-01 | 9.488E-02 | -4.493E-02 | 1.166E-02 | -1.184E-03 |
| 11 | -4.798 | -3.587E-01 | 2.817E-01 | -1.99E-01 | 1.108E-01 | -4.086E-02 | 8.234E-03 | -6.689E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.925 | mm | 0.0117 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
