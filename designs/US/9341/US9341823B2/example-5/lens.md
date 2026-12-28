# Miniature camera lens, 5 elements, 2.924 mm, f/2.46

- lens: US9341823B2/example-5
- source: US9341823B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.924
- f_number: 2.46
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.924 mm at f/2.46, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 1.011 | 0.442 | 1.544 / 55.57 | element 1, asphere |
| 3 | -20.764 | 0.048 | air | asphere |
| 4 | -4.32 | 0.234 | 1.639 / 23.25 | element 2, asphere |
| 5 | 5.237 | 0.28 | air | asphere |
| 6 | 31.377 | 0.266 | 1.535 / 55.66 | element 3, asphere |
| 7 | 16.307 | 0.277 | air | asphere |
| 8 | -2.057 | 0.289 | 1.639 / 23.25 | element 4, asphere |
| 9 | -3.146 | 0.059 | air | asphere |
| 10 | 1.093 | 0.526 | 1.535 / 55.66 | element 5, asphere |
| 11 | 0.959 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.17 |  |
| 13 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.04189 | -5.952E-02 | 2.377E-01 | -1.967E+00 | 3.87E+00 | -4.291E+00 | -4.355E+00 | 0 |
| 3 | 29.86 | -1.13E-02 | -1.99E+00 | 1.229E+01 | -4.197E+01 | 6.014E+01 | -2.592E+01 | 0 |
| 4 | -120.9 | 9.437E-02 | -1.087E+00 | 1.112E+01 | -4.137E+01 | 6.352E+01 | -2.292E+01 | 0 |
| 5 | 49.1 | 2.28E-01 | 8.318E-01 | -3.161E+00 | 1.326E+01 | -3.13E+01 | 3.811E+01 | 0 |
| 6 | -0.4616 | -3.021E-01 | 1.14E-01 | -1.075E+01 | 7.839E+01 | -2.544E+02 | 3.999E+02 | -2.538E+02 |
| 7 | 0.2145 | 2.327E-01 | -2.511E+00 | 3.477E+00 | 5.533E+00 | -2.508E+01 | 3.183E+01 | -1.423E+01 |
| 8 | -19.64 | 1.437E+00 | -5.267E+00 | 1.059E+01 | -1.621E+01 | 1.668E+01 | -1.028E+01 | 2.704E+00 |
| 9 | 3.181 | 8.598E-01 | -2.063E+00 | 2.377E+00 | -1.759E+00 | 7.859E-01 | -1.794E-01 | 1.489E-02 |
| 10 | -3.653 | -6.75E-01 | 4.518E-01 | -1.851E-01 | 9.483E-02 | -4.499E-02 | 1.158E-02 | -1.159E-03 |
| 11 | -4.871 | -3.481E-01 | 2.734E-01 | -1.988E-01 | 1.111E-01 | -4.075E-02 | 8.226E-03 | -6.732E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.924 | mm | 0.0117 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
