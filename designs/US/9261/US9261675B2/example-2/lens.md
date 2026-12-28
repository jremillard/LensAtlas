# Miniature camera lens, 5 elements, 3.774 mm, f/2.27

- lens: US9261675B2/example-2
- source: US9261675B2
- example: Example 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.774
- f_number: 2.27
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.774 mm at f/2.27, with a half field of 37.3 degrees.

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
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.517 | 0.532 | 1.544 / 55.57 | element 1, asphere |
| 3 | -9.324 | 0.066 | air | asphere |
| 4 | -5.469 | 0.243 | 1.639 / 23.25 | element 2, asphere |
| 5 | 5.471 | 0.303 | air | asphere |
| 6 | 8.463 | 0.26 | 1.639 / 23.25 | element 3, asphere |
| 7 | 8.684 | 0.458 | air | asphere |
| 8 | -1.598 | 0.484 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.795 | 0.345 | air | asphere |
| 10 | -15.718 | 0.376 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.343 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.86 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.1978 | -3.534E-02 | 6.089E-02 | -2.966E-01 | 4.244E-01 | -3.55E-01 | 4.786E-02 |
| 3 | 0 | -1.021E-01 | 5.811E-01 | -1.874E+00 | 3.535E+00 | -3.847E+00 | 1.667E+00 |
| 4 | 0 | -7.955E-02 | 9.173E-01 | -2.702E+00 | 4.988E+00 | -5.214E+00 | 2.21E+00 |
| 5 | -1.638 | -1.088E-01 | 4.886E-01 | -1.394E+00 | 2.401E+00 | -2.561E+00 | 9.662E-01 |
| 6 | 0 | -3.914E-01 | 1.264E-01 | -8.192E-01 | 1.424E+00 | -1.17E+00 | 4.154E-01 |
| 7 | 0 | -2.374E-01 | 5.316E-02 | -1.494E-01 | 1.793E-01 | 1.21E-02 | 3.133E-02 |
| 8 | 0 | -1.328E-02 | 1.946E-01 | -9.674E-02 | -1.301E-01 | 1.995E-01 | -7.804E-02 |
| 9 | -2.366 | -1.11E-01 | 8.742E-02 | 1.052E-02 | 1.796E-02 | -2.484E-02 | 4.556E-03 |
| 10 | 0 | -3.108E-02 | -1.837E-02 | 1.1E-02 | -2.594E-03 | 3.787E-04 | -2.828E-05 |
| 11 | -9.659 | -8.148E-02 | 2.881E-02 | -1.037E-02 | 2.2E-03 | -2.538E-04 | 9.825E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.774 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
