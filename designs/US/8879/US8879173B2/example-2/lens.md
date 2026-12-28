# Miniature camera lens, 4 elements, 3.89 mm, f/2.9

- lens: US8879173B2/example-2
- source: US8879173B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.9
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.89 mm at f/2.9, with a half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.598 | 0.34 | 1.585 / 29 | element 1, asphere |
| 2 | 1.493 | 0.14 | air | asphere |
| 3 | infinity | 0.01 | air | stop |
| 4 | 1.114 | 0.45 | 1.5247 / 56.2 | element 2, asphere |
| 5 | 24.224 | 1.125 | air | asphere |
| 6 | -0.598 | 0.35 | 1.585 / 29 | element 3, asphere |
| 7 | -1.209 | 0.02 | air | asphere |
| 8 | 1.048 | 0.86 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 2.346 | 0.28 | air | asphere |
| 10 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 11 | infinity | 1.116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.7229 | -1.843E-01 | 5.665E-02 | 1.98E-02 | -1.3E-01 | 2.131E-02 | 2.4E-01 | -1.804E-01 |
| 2 | -8.523 | -1.139E-01 | -1.614E-01 | 1.731E-01 | 2.436E-01 | -1.492E-01 | -9.29E-01 | 9.487E-01 |
| 4 | -3.15 | 1.026E-01 | -7.461E-03 | -7.196E-02 | 8.727E-02 | 8.993E-02 | -5.004E-02 | -4.095E-01 |
| 5 | -3177 | 9.059E-02 | -5.682E-03 | -2.171E-02 | -2.385E-01 | 1.271E-04 | 2.996E-01 | -2.937E-01 |
| 6 | -3.005 | -2.15E-01 | -2.473E-01 | -1.066E-01 | 4.96E-02 | 1.173E-01 | -3.862E-02 | -4.574E-01 |
| 7 | -3.065 | -7.001E-02 | -4.586E-02 | -3.139E-03 | 1.211E-02 | 8.984E-03 | 3.268E-03 | -1.849E-03 |
| 8 | -7.241 | -5.166E-03 | -1.886E-03 | 3.678E-04 | 8.219E-05 | -3.132E-06 | -4.627E-06 | 3.669E-07 |
| 9 | -10.99 | -1.009E-02 | -9.874E-04 | 5.96E-05 | 1.283E-05 | 2.616E-06 | 6.416E-07 | -2.415E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.77 | mm | 0.0542 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.57 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
