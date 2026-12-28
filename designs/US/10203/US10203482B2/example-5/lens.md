# Miniature camera lens, 6 elements, 3.83 mm, f/2.15

- lens: US10203482B2/example-5
- source: US10203482B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.15
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.83 mm at f/2.15, with a half field of 39 degrees.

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
| 1 | infinity | -0.257 | air | stop |
| 2 | 1.47 | 0.573 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 5.162 | 0.021 | air | asphere |
| 4 | 5.042 | 0.223 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.593 | 0.245 | air | asphere |
| 6 | 3.75 | 0.361 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 5.16 | 0.252 | air | asphere |
| 8 | 4.525 | 0.32 | 1.6391 / 23.25 | element 4, asphere |
| 9 | 3.397 | 0.31 | air | asphere |
| 10 | 15.298 | 0.527 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.303 | 0.101 | air | asphere |
| 12 | -13.47 | 0.508 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.108 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.549 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.078 | 3.168E-02 | 4.98E-02 | -1.736E-01 | 2.593E-01 | -1.941E-01 | 1.686E-02 | 0 |
| 3 | 0.332 | -3.84E-01 | 4.008E-01 | 1.821E+00 | -6.565E+00 | 8.564E+00 | -5.202E+00 | 1.22E+00 |
| 4 | -8.751 | -4.028E-01 | 5.842E-01 | 1.888E+00 | -7.513E+00 | 1.062E+01 | -7.009E+00 | 1.818E+00 |
| 5 | -30.71 | 8.816E-02 | -4.61E-02 | 6.821E-01 | -1.707E+00 | 1.968E+00 | -8.38E-01 | 4.273E-02 |
| 6 | 0 | -1.367E-01 | 2.134E-01 | -1.19E+00 | 3.493E+00 | -5.729E+00 | 4.823E+00 | -1.539E+00 |
| 7 | 0 | -1.311E-01 | 1.223E-01 | -2.058E-01 | -1.454E-01 | 7.387E-01 | -8.386E-01 | 3.527E-01 |
| 8 | 0 | -2.588E-01 | 2.378E-01 | -1.892E-01 | 3.666E-02 | 3.159E-02 | -2.498E-02 | 0 |
| 9 | 0 | -2.643E-01 | 2.097E-01 | -1.82E-01 | 1.247E-01 | -3.977E-02 | 9.051E-05 | 1.596E-03 |
| 10 | 0 | 7.689E-02 | -4.853E-02 | -2.715E-02 | 1.353E-02 | -2.325E-03 | 5.748E-04 | -7.488E-05 |
| 11 | -8.035 | 1.087E-01 | 6.958E-02 | -1.569E-01 | 9.217E-02 | -2.788E-02 | 4.564E-03 | -3.209E-04 |
| 12 | 0 | -9.204E-02 | -2.832E-02 | 4.708E-02 | -1.656E-02 | 2.504E-03 | -1.433E-04 | -1.054E-07 |
| 13 | -7.692 | -1.091E-01 | 4.746E-02 | -1.72E-02 | 3.834E-03 | -4.601E-04 | 2.27E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.14 | mm | 0.0628 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
