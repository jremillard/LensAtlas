# Miniature camera lens, 5 elements, 3.1 mm, f/2.44

- lens: US9880372B2/example-1
- source: US9880372B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.1
- f_number: 2.44
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.1 mm at f/2.44, with a half field of 43.9 degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.038 | air | stop |
| 2 | 2.307 | 0.57 | 1.544 / 55.57 | element 1, asphere |
| 3 | -4.389 | 0.294 | air | asphere |
| 4 | -1.941 | 0.24 | 1.635 / 23.91 | element 2, asphere |
| 5 | -9.257 | 0.03 | air | asphere |
| 6 | 22.028 | 0.392 | 1.544 / 55.57 | element 3, asphere |
| 7 | -10.164 | 0.178 | air | asphere |
| 8 | -2.074 | 0.477 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.88 | 0.03 | air | asphere |
| 10 | 3.9 | 0.808 | 1.544 / 55.57 | element 5, asphere |
| 11 | 0.992 | 0.32 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.824 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.499E-02 | -1.121E-01 | -2.832E-03 | -2.021E-01 | -2.03E-01 | 0 | 0 |
| 3 | 0 | -2.26E-01 | -9.348E-02 | 1.82E-02 | -1.01E-01 | 2.676E-01 | -3.692E-01 | 0 |
| 4 | 0 | -2.763E-01 | 1.893E-01 | 9.114E-02 | 6.334E-02 | -8.906E-02 | -1.363E-02 | 0 |
| 5 | 0 | -1.582E-01 | 2.256E-01 | 3.35E-02 | -1.695E-01 | 1.07E-01 | -4.214E-02 | 0 |
| 6 | 0 | -1.026E-01 | -3.257E-02 | 1.811E-01 | -9.791E-02 | 2.978E-02 | -1.99E-02 | 0 |
| 7 | 0 | -8.7E-02 | -1.003E-02 | -1.091E-02 | 3.125E-03 | 4.941E-03 | 8.576E-03 | 0 |
| 8 | 0 | 4.407E-02 | 3.671E-03 | -9.978E-03 | -2.229E-03 | 2.221E-03 | 4.747E-03 | 0 |
| 9 | -0.8362 | 1.88E-01 | -1.021E-01 | 9.964E-02 | -2.872E-02 | 1.054E-02 | 2.131E-03 | -2.666E-03 |
| 10 | 0 | -1.546E-01 | 3.839E-02 | -1.634E-02 | 8.434E-03 | -1.888E-03 | 2.271E-04 | -2.389E-05 |
| 11 | -5.275 | -7.491E-02 | 2.715E-02 | -8.843E-03 | 2.001E-03 | -3.041E-04 | 2.822E-05 | -1.308E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.28 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.9 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
