# Miniature camera lens, 6 elements, 4.96 mm, f/2.3

- lens: US10678020B2/example-6
- source: US10678020B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.96
- f_number: 2.3
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.96 mm at f/2.3, with a half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.503 | 0.9151 | 1.544 / 55.86 | element 1, asphere |
| 2 | -4.5546 | 0.04 | air | asphere |
| 3 | -12.6914 | 0.3041 | 1.661 / 20.37 | element 2, stop, asphere |
| 4 | 4.7341 | 0.2239 | air | asphere |
| 5 | -39.5113 | 0.2724 | 1.535 / 55.66 | element 3, asphere |
| 6 | 7.6098 | 0.601 | air | asphere |
| 7 | -2.345 | 0.2 | 1.544 / 55.86 | element 4, asphere |
| 8 | -10.0664 | 0.3556 | air | asphere |
| 9 | 20.0471 | 0.306 | 1.661 / 20.37 | element 5, asphere |
| 10 | -8.2068 | 0.2217 | air | asphere |
| 11 | -8.0146 | 0.3387 | 1.661 / 20.37 | element 6, asphere |
| 12 | 10.1383 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.4252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.270109 | 3.234044E-02 | 6.090247E-03 | -1.740351E-02 | 2.209602E-02 | -1.992562E-02 | 8.725961E-03 | -1.116944E-03 |
| 2 | -0.08213839 | -2.663315E-02 | 3.393665E-01 | -9.136012E-01 | 1.406013E+00 | -1.265039E+00 | 6.19646E-01 | -1.273519E-01 |
| 3 | 0 | 1.247026E-02 | 3.539479E-01 | -9.228962E-01 | 1.279474E+00 | -8.696693E-01 | 1.798612E-01 | 4.331572E-02 |
| 4 | 3.860805 | 1.14269E-01 | 9.892606E-02 | -2.809233E-02 | -6.44848E-01 | 2.284565E+00 | -3.01665E+00 | 1.572792E+00 |
| 5 | 0 | 9.281122E-02 | 3.687457E-02 | 1.748282E-02 | -7.505337E-02 | 1.692729E-01 | 0 | 0 |
| 6 | 0 | -4.788385E-02 | 1.168039E-02 | -9.995571E-02 | 1.305287E-02 | -3.501296E-02 | 0 | 0 |
| 7 | 6.600927 | -3.984977E-01 | 4.622521E-01 | -2.932797E-01 | -2.096377E-01 | -4.532872E-01 | 0 | 0 |
| 8 | 98.99756 | -3.705253E-01 | 5.22746E-01 | -8.194119E-02 | -4.891348E-01 | 2.951865E-01 | 0 | 0 |
| 9 | 0 | -1.113174E-01 | -3.738109E-01 | 7.830376E-01 | -9.484277E-01 | 6.190533E-01 | -1.665159E-01 | 0 |
| 10 | 41.82418 | -1.024633E-01 | -2.906657E-01 | 4.935314E-01 | -3.996107E-01 | 1.964607E-01 | -4.045901E-02 | 0 |
| 11 | 8.042867 | -4.557467E-01 | 2.712071E-01 | 1.17597E-01 | -1.492934E-01 | 3.629024E-02 | 0 | 0 |
| 12 | 47.05091 | -4.393905E-01 | 3.635209E-01 | -1.711688E-01 | 4.450149E-02 | -5.913097E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.96 | mm | 0.0198 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.86 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.0 deg | 1.66 | mm | 0.0332 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.870486): printed bf is the table distance from r12 to the
  image plane with the filter in air (0.864), not the paraxial focus (0.870).
