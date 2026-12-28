# Miniature camera lens, 5 elements, 2.839 mm, f/2.41

- lens: US9341823B2/example-7
- source: US9341823B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.839
- f_number: 2.41
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.839 mm at f/2.41, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 1.008 | 0.456 | 1.544 / 55.57 | element 1, asphere |
| 3 | 42.064 | 0.033 | air | asphere |
| 4 | -6.408 | 0.21 | 1.639 / 23.25 | element 2, asphere |
| 5 | 4.99 | 0.295 | air | asphere |
| 6 | 95 | 0.23 | 1.535 / 55.66 | element 3, asphere |
| 7 | 30.114 | 0.274 | air | asphere |
| 8 | -1.895 | 0.292 | 1.639 / 23.25 | element 4, asphere |
| 9 | -2.595 | 0.03 | air | asphere |
| 10 | 1.061 | 0.539 | 1.535 / 55.66 | element 5, asphere |
| 11 | 0.891 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.806E-02 | 2.877E-01 | -1.768E+00 | 3.86E+00 | -4.148E+00 | -4.355E+00 | 0 |
| 3 | 0 | -2.978E-02 | -1.972E+00 | 1.209E+01 | -4.19E+01 | 5.998E+01 | -2.499E+01 | 0 |
| 4 | -262.2 | 8.556E-02 | -1.237E+00 | 1.113E+01 | -4.195E+01 | 6.417E+01 | -2.377E+01 | 0 |
| 5 | 56.59 | 1.73E-01 | 8.373E-01 | -2.953E+00 | 1.08E+01 | -2.938E+01 | 3.811E+01 | 0 |
| 6 | 0 | -2.12E-01 | -2.195E-01 | -1.012E+01 | 7.791E+01 | -2.544E+02 | 3.999E+02 | -2.538E+02 |
| 7 | 0 | 2.142E-01 | -2.396E+00 | 3.28E+00 | 5.637E+00 | -2.494E+01 | 3.177E+01 | -1.401E+01 |
| 8 | -20.11 | 1.48E+00 | -5.356E+00 | 1.081E+01 | -1.631E+01 | 1.661E+01 | -1.047E+01 | 3.062E+00 |
| 9 | -6.981 | 8.858E-01 | -2.096E+00 | 2.373E+00 | -1.75E+00 | 7.937E-01 | -1.777E-01 | 1.058E-02 |
| 10 | -4.876 | -6.458E-01 | 4.483E-01 | -1.879E-01 | 9.458E-02 | -4.484E-02 | 1.173E-02 | -1.197E-03 |
| 11 | -5.237 | -3.403E-01 | 2.73E-01 | -1.995E-01 | 1.113E-01 | -4.106E-02 | 8.246E-03 | -6.594E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.839 | mm | 0.0114 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.4 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
