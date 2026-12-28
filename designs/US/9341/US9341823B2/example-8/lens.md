# Miniature camera lens, 5 elements, 2.949 mm, f/2.43

- lens: US9341823B2/example-8
- source: US9341823B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.949
- f_number: 2.43
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.949 mm at f/2.43, with a half field of 37.3 degrees.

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
| 1 | infinity | -0.165 | air | stop |
| 2 | 1.018 | 0.438 | 1.544 / 55.57 | element 1, asphere |
| 3 | 5.93 | 0.031 | air | asphere |
| 4 | 95 | 0.21 | 1.635 / 23.97 | element 2, asphere |
| 5 | 4.866 | 0.318 | air | asphere |
| 6 | -5.968 | 0.25 | 1.614 / 25.58 | element 3, asphere |
| 7 | -8.677 | 0.246 | air | asphere |
| 8 | -3.085 | 0.278 | 1.614 / 25.58 | element 4, asphere |
| 9 | -6.702 | 0.095 | air | asphere |
| 10 | 1.24 | 0.585 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.102 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.322 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.969E-02 | 2.309E-01 | -1.87E+00 | 4.287E+00 | -4.18E+00 | -4.355E+00 | 0 |
| 3 | 0 | -7.269E-02 | -2.043E+00 | 1.197E+01 | -4.139E+01 | 6.007E+01 | -2.533E+01 | 0 |
| 4 | 0 | 9.271E-02 | -1.213E+00 | 1.095E+01 | -4.177E+01 | 6.389E+01 | -2.31E+01 | 0 |
| 5 | 56.27 | 1.289E-01 | 8.378E-01 | -2.463E+00 | 1.023E+01 | -3.111E+01 | 3.811E+01 | 0 |
| 6 | 0 | -1.513E-01 | -7.55E-02 | -1.04E+01 | 7.846E+01 | -2.544E+02 | 3.999E+02 | -2.538E+02 |
| 7 | 0 | 2.557E-01 | -2.342E+00 | 3.369E+00 | 5.58E+00 | -2.491E+01 | 3.181E+01 | -1.42E+01 |
| 8 | 0.3318 | 1.474E+00 | -5.303E+00 | 1.066E+01 | -1.642E+01 | 1.74E+01 | -1.098E+01 | 2.962E+00 |
| 9 | 16.73 | 7.663E-01 | -2.023E+00 | 2.397E+00 | -1.747E+00 | 7.842E-01 | -1.833E-01 | 1.274E-02 |
| 10 | -2.337 | -6.643E-01 | 4.459E-01 | -1.871E-01 | 9.453E-02 | -4.483E-02 | 1.17E-02 | -1.185E-03 |
| 11 | -4.193 | -3.499E-01 | 2.763E-01 | -1.983E-01 | 1.107E-01 | -4.099E-02 | 8.271E-03 | -6.698E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.949 | mm | 0.0118 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
