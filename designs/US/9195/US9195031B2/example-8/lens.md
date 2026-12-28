# Miniature camera lens, 5 elements, 3.41 mm, f/2.24

- lens: US9195031B2/example-8
- source: US9195031B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 2.24
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.41 mm at f/2.24, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 1.524 | 0.508 | 1.544 / 55.57 | element 1, asphere |
| 3 | 38.148 | 0.056 | air | asphere |
| 4 | 17.629 | 0.229 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.156 | 0.216 | air | asphere |
| 6 | 2.216 | 0.309 | 1.544 / 55.57 | element 3, asphere |
| 7 | 3.859 | 0.49 | air | asphere |
| 8 | -2.974 | 0.553 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.813 | 0.206 | air | asphere |
| 10 | -20.439 | 0.378 | 1.535 / 56.16 | element 5, asphere |
| 11 | 0.973 | 0.25 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.773 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.2244 | -1.043E-02 | -4.942E-02 | 1.339E-02 | -1.003E-01 | 3.042E-01 | -4.1E-01 |
| 3 | 0 | -2.143E-01 | 1.012E+00 | -2.884E+00 | 4.539E+00 | -4.551E+00 | 1.966E+00 |
| 4 | 0 | -3.155E-01 | 1.639E+00 | -4.118E+00 | 6.281E+00 | -6.306E+00 | 2.948E+00 |
| 5 | -10.97 | -1.066E-01 | 8.038E-01 | -1.366E+00 | 1.539E+00 | -1.367E+00 | 6.429E-01 |
| 6 | 0 | -2.504E-01 | 1.299E-01 | -9.426E-02 | 1.765E-01 | -1.021E-01 | 0 |
| 7 | 0 | -1.028E-01 | -1.514E-02 | -7.072E-02 | 8.306E-02 | 0 | 0 |
| 8 | 0 | -1.293E-02 | 6.409E-02 | -3.081E-02 | -4.417E-02 | 2.357E-02 | 0 |
| 9 | -3.523 | -1.407E-01 | 1.22E-01 | -3.18E-02 | 2.362E-02 | -1.486E-02 | 2.515E-03 |
| 10 | 0 | -1.208E-01 | 3.208E-02 | 6.007E-03 | -3.603E-03 | 5.28E-04 | -2.564E-05 |
| 11 | -7.318 | -1.106E-01 | 4.74E-02 | -1.614E-02 | 3.435E-03 | -4.287E-04 | 2.416E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.17 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.8 deg | 2.86 | mm | 0.0572 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
