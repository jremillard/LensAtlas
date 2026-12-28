# Miniature camera lens, 5 elements, 2.99 mm, f/2

- lens: US9535235B2/example-3
- source: US9535235B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 2.99 mm at f/2, with a
half field of 37.5 degrees.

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
| 1 | infinity | -0.21 | air | stop |
| 2 | 1.282 | 0.477 | 1.544 / 55.57 | element 1, asphere |
| 3 | 20.754 | 0.051 | air | asphere |
| 4 | 10.755 | 0.185 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.539 | 0.332 | air | asphere |
| 6 | infinity | 0.322 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.318 | air | asphere |
| 8 | -8.022 | 0.456 | 1.544 / 55.57 | element 3, asphere |
| 9 | -0.825 | 0.023 | air | asphere |
| 10 | 2.066 | 0.201 | 1.535 / 56.16 | element 4, asphere |
| 11 | 0.865 | 0.285 | air | asphere |
| 12 | -2.7187 | 0.202 | 1.535 / 56.16 | element 5, asphere |
| 13 | 3.5886 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.493 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.293 | -1.049E-01 | 1.231E-01 | -9.581E-01 | 8.715E-01 | 1.106E+00 | -2.855E+00 |
| 3 | 0 | -4.594E-01 | 2.171E+00 | -7.603E+00 | 1.786E+01 | -2.483E+01 | 1.387E+01 |
| 4 | 0 | -6.812E-01 | 3.685E+00 | -1.145E+01 | 2.469E+01 | -3.313E+01 | 1.904E+01 |
| 5 | -12.71 | -2.04E-01 | 1.741E+00 | -3.786E+00 | 6.144E+00 | -7.266E+00 | 4.255E+00 |
| 6 | 0 | -3.816E-01 | 2.561E-01 | -2.727E-01 | 9.869E-01 | -6.473E-01 | 0 |
| 7 | 0 | -3.82E-01 | 1.933E-01 | -2.178E-01 | 2.846E-01 | 0 | 0 |
| 8 | 0 | 5.736E-02 | -1.925E-01 | 2.738E-04 | 1.566E-01 | -8.735E-02 | 0 |
| 9 | -6.986 | -1.275E-01 | 1.794E-01 | -1.991E-01 | 1.463E-01 | -4.306E-02 | 9.832E-04 |
| 10 | 0 | -4.381E-01 | 1.1E-01 | 1.595E-02 | -7.046E-03 | 2.14E-03 | -9.371E-04 |
| 11 | -9.974 | -1.733E-01 | 1.042E-01 | -4.139E-02 | 1.212E-02 | -3.154E-03 | 3.888E-04 |
| 12 | 0 | 1.058E-01 | -2.174E-02 | -2.151E-04 | 3.759E-04 | 0 | 0 |
| 13 | 0 | -1.012E-01 | 1.478E-02 | 8.756E-04 | -3.461E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.012 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.73 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
