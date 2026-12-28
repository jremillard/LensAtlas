# Miniature camera lens, 6 elements, 5.24 mm, f/2.4

- lens: US9804359B2/example-5
- source: US9804359B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.24
- f_number: 2.4
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.24 mm at f/2.4, with a half field of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.808 | 0.599 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 69.814 | 0.035 | air | asphere |
| 3 | 14.102 | 0.239 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 3.128 | 0.367 | air | asphere |
| 5 | 3.37 | 0.272 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 3.081 | 0.068 | air | asphere |
| 7 | 22.344 | 1.449 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -4.429 | 0.426 | air | asphere |
| 9 | 53.314 | 0.899 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 21.976 | 0.224 | air | asphere |
| 11 | -5.646 | 0.616 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 4.12 | 0.14 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.593 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.557E-03 | 1.553E-02 | -2.487E-02 | 1.014E-02 | 7.287E-03 | -5.548E-03 | -7.427E-04 |
| 2 | 0 | 1.957E-01 | -4.863E-01 | 5.797E-01 | -3.684E-01 | 1.009E-01 | 2.639E-03 | -6.075E-03 |
| 3 | 0 | 2.043E-01 | -5.043E-01 | 6.015E-01 | -3.343E-01 | 4.371E-02 | 3.051E-02 | -8.238E-03 |
| 4 | 0 | 5.405E-02 | -1.039E-01 | 1.503E-01 | -6.189E-02 | -4.7E-03 | 4.611E-03 | 3.742E-03 |
| 5 | 0 | -1.078E-01 | -5.283E-02 | 5.993E-02 | -5.901E-02 | 5.484E-02 | -4.046E-02 | 1.3E-02 |
| 6 | 0 | -9.475E-02 | -1.889E-02 | -9.223E-04 | 1.652E-02 | -1.303E-02 | 2.006E-03 | 1.614E-03 |
| 7 | 0 | 3.665E-03 | 2.288E-02 | -2.544E-02 | 9.969E-03 | -2.296E-04 | 3.257E-04 | -2.577E-04 |
| 8 | 0 | -3.951E-02 | 3.025E-02 | -1.547E-02 | 6.984E-03 | -4.257E-04 | -6.366E-04 | 1.345E-04 |
| 9 | 0 | -8.063E-02 | 6.828E-03 | -8.469E-03 | 9.513E-04 | 1.058E-03 | -4.56E-04 | 6.425E-05 |
| 10 | 0 | -5.865E-03 | -1.177E-02 | 1.617E-03 | 2.259E-05 | 3.791E-07 | -7.731E-09 | -1.444E-07 |
| 11 | 0 | -1.229E-02 | 1.641E-03 | 6.462E-05 | 8.296E-06 | -3.238E-06 | 1.512E-07 | -3.683E-09 |
| 12 | 0 | -5.783E-02 | 1.199E-02 | -1.296E-03 | 5.588E-05 | -4.218E-07 | 3.508E-08 | -5.051E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.24 | mm | 0.021 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.462 | mm | 0.0277 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.378 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -100.228 | mm | 0.802 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.048 | mm | 0.0564 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -59.492 | mm | 0.476 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
