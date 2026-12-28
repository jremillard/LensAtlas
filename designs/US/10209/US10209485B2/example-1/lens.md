# Miniature camera lens, 4 elements, 2.5 mm, f/2.1

- lens: US10209485B2/example-1
- source: US10209485B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 2.1
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.5 mm at f/2.1, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.104 | 0.428 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 3.005 | 0.332 | air | asphere |
| 4 | -7.371 | 0.2 | 1.6503 / 21.54 | element 2, asphere |
| 5 | -28.109 | 0.191 | air | asphere |
| 6 | -1.931 | 0.6 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -0.697 | 0.036 | air | asphere |
| 8 | 2.361 | 0.447 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 0.66 | 0.232 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.614 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.672E-02 | -1.127E-01 | 5.258E-01 | -8.809E-01 | 0 | 0 | 0 |
| 3 | 0 | -4.268E-03 | -4.674E-01 | 1.381E+00 | -3.296E+00 | 5.946E-01 | 0 | 0 |
| 4 | 0 | -3.875E-01 | -1.485E+00 | 3.42E+00 | -6.712E+00 | 7.042E+00 | 0 | 0 |
| 5 | -9.778 | -2.667E-02 | -1.27E+00 | 2.595E+00 | -2.805E+00 | 1.267E+00 | 2.439E+00 | 0 |
| 6 | 0 | 5.595E-01 | -8.03E-01 | 6.128E-01 | -1.774E-01 | -7.912E-03 | 0 | 0 |
| 7 | -4.016 | -2.912E-01 | 7.065E-01 | -9.996E-01 | 1.318E+00 | -1.089E+00 | 4.514E-01 | -7.367E-02 |
| 8 | 0 | -4.937E-01 | 4.315E-01 | -3.89E-01 | 2.94E-01 | -1.318E-01 | 3.04E-02 | -2.822E-03 |
| 9 | -5.205 | -2.377E-01 | 2.1E-01 | -1.57E-01 | 7.757E-02 | -2.371E-02 | 3.981E-03 | -2.761E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.42 | mm | 0.123 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.89 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.0 deg | 2.29 | mm | 0.0458 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
