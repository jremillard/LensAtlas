# Miniature camera lens, 6 elements, 3.03 mm, f/2

- lens: US9678313B2/example-4
- source: US9678313B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: 2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.03 mm at f/2, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.208 | air | stop |
| 2 | 1.3099 | 0.444 | 1.544 / 55.57 | element 1, asphere |
| 3 | 9.4262 | 0.084 | air | asphere |
| 4 | 5.696 | 0.185 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.6352 | 0.161 | air | asphere |
| 6 | 2.2921 | 0.324 | 1.535 / 56.16 | element 3, asphere |
| 7 | -90 | 0.368 | air | asphere |
| 8 | -1.4058 | 0.493 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.7785 | 0.015 | air | asphere |
| 10 | 3.1233 | 0.364 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.2069 | 0.282 | air | asphere |
| 12 | -1.9909 | 0.202 | 1.535 / 56.16 | element 6, asphere |
| 13 | -90 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.449 | -1.184E-01 | 1.481E-01 | -9.474E-01 | 9.585E-01 | 9.423E-01 | -2.839E+00 |
| 3 | 0 | -3.19E-01 | 2.059E+00 | -7.415E+00 | 1.734E+01 | -2.544E+01 | 1.524E+01 |
| 4 | 0 | -6.755E-01 | 3.825E+00 | -1.175E+01 | 2.402E+01 | -3.313E+01 | 2.035E+01 |
| 5 | -16.87 | -1.772E-01 | 1.703E+00 | -3.927E+00 | 5.926E+00 | -7.209E+00 | 4.51E+00 |
| 6 | 0 | -3.241E-01 | 4.171E-01 | -6.59E-01 | 1.271E+00 | -8.058E-01 | 0 |
| 7 | 0 | -8.044E-02 | 2.924E-02 | -3.955E-01 | 5.636E-01 | 0 | 0 |
| 8 | 0 | 1.995E-01 | -1.69E-01 | 1.705E-01 | -1.021E-01 | 1.693E-03 | 0 |
| 9 | -4.031 | -2.473E-01 | 3.123E-01 | -1.793E-01 | 1.159E-01 | -5.39E-02 | 5.944E-03 |
| 10 | 0 | -3.32E-01 | 7.333E-02 | -1.069E-02 | -1.693E-02 | 3.76E-03 | 3.89E-03 |
| 11 | -13.51 | -1.637E-01 | 8.341E-02 | -3.566E-02 | 1.2E-02 | -3.468E-03 | 4.64E-04 |
| 12 | 0 | 1.394E-01 | -3.01E-02 | -7.976E-04 | 1.262E-03 | 0 | 0 |
| 13 | 0 | -8.075E-03 | -9.692E-03 | 8.946E-04 | 1.651E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.74 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
