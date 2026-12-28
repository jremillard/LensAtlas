# Miniature camera lens, 5 elements, 2.76 mm, f/2.41

- lens: US9341823B2/example-10
- source: US9341823B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.41
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.76 mm at f/2.41, with a half field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 0.979 | 0.413 | 1.544 / 55.57 | element 1, asphere |
| 3 | 4.515 | 0.047 | air | asphere |
| 4 | 89.131 | 0.21 | 1.639 / 23.25 | element 2, asphere |
| 5 | 5.241 | 0.283 | air | asphere |
| 6 | -7.535 | 0.229 | 1.535 / 55.66 | element 3, asphere |
| 7 | -8.543 | 0.251 | air | asphere |
| 8 | -3.233 | 0.294 | 1.639 / 23.25 | element 4, asphere |
| 9 | -6.318 | 0.042 | air | asphere |
| 10 | 1.086 | 0.509 | 1.535 / 55.66 | element 5, asphere |
| 11 | 0.921 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.668E-02 | 2.506E-01 | -1.677E+00 | 3.666E+00 | -3.994E+00 | -4.355E+00 | 0 |
| 3 | 0 | -5.9E-02 | -2.017E+00 | 1.19E+01 | -4.127E+01 | 6.008E+01 | -2.517E+01 | 0 |
| 4 | 0 | 9.466E-02 | -1.298E+00 | 1.114E+01 | -4.131E+01 | 6.393E+01 | -2.337E+01 | 0 |
| 5 | 64.91 | 1.534E-01 | 9.612E-01 | -3.229E+00 | 1.254E+01 | -3.088E+01 | 3.811E+01 | 0 |
| 6 | 0 | -9.712E-02 | -1.139E-01 | -9.826E+00 | 7.73E+01 | -2.544E+02 | 3.999E+02 | -2.538E+02 |
| 7 | 0 | 2.123E-01 | -2.23E+00 | 3.5E+00 | 5.491E+00 | -2.517E+01 | 3.184E+01 | -1.412E+01 |
| 8 | 4.746 | 1.433E+00 | -5.232E+00 | 1.07E+01 | -1.633E+01 | 1.682E+01 | -1.031E+01 | 2.798E+00 |
| 9 | 4.971 | 7.69E-01 | -2.033E+00 | 2.392E+00 | -1.755E+00 | 7.871E-01 | -1.814E-01 | 1.264E-02 |
| 10 | -5.024 | -6.513E-01 | 4.468E-01 | -1.87E-01 | 9.469E-02 | -4.499E-02 | 1.166E-02 | -1.163E-03 |
| 11 | -4.953 | -3.747E-01 | 2.907E-01 | -2E-01 | 1.102E-01 | -4.109E-02 | 8.269E-03 | -6.533E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.7 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
