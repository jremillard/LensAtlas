# Miniature camera lens, 6 elements, 3.56 mm, f/2.1

- lens: US9366841B2/example-8
- source: US9366841B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.1
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.56 mm at f/2.1, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 2.171 | 0.536 | 1.535 / 56.1 | element 1, asphere |
| 3 | -16.716 | 0.068 | air | asphere |
| 4 | 2.32 | 0.324 | 1.6355 / 24 | element 2, asphere |
| 5 | 1.345 | 0.326 | air | asphere |
| 6 | 2.849 | 0.493 | 1.535 / 56.1 | element 3, asphere |
| 7 | -102.129 | 0.199 | air | asphere |
| 8 | -1.11 | 0.366 | 1.6355 / 24 | element 4, asphere |
| 9 | -1.971 | 0.029 | air | asphere |
| 10 | 1.932 | 0.56 | 1.535 / 56.1 | element 5, asphere |
| 11 | -1.937 | 0.107 | air | asphere |
| 12 | -3.634 | 0.511 | 1.535 / 56.1 | element 6, asphere |
| 13 | 1.671 | 0.13 | air | asphere |
| 14 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.895 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.783E-03 | 7.62E-02 | -3.686E-01 | 8.5E-01 | -1.015E+00 | 4.39E-01 | 0 |
| 3 | 0 | -5.979E-02 | 2.75E-01 | -6.564E-01 | 6.601E-01 | -5.199E-01 | 2.507E-01 | 0 |
| 4 | -28.76 | 5.087E-02 | -1.171E-01 | 1.793E-01 | -5.658E-01 | 4.08E-01 | 0 | 0 |
| 5 | -5.319 | -3.335E-02 | 1.622E-01 | -3.286E-01 | 1.376E-01 | -7.74E-02 | 5.504E-02 | 1.64E-02 |
| 6 | 0 | -1.151E-01 | 3.794E-03 | 5.356E-02 | -1.007E-01 | 2.535E-02 | 0 | 0 |
| 7 | 0 | -7.498E-02 | 7.839E-02 | -2.25E-01 | 6.004E-02 | 9.249E-02 | 5.964E-02 | -8.689E-02 |
| 8 | 0 | 4.826E-01 | -1.856E-01 | 1.117E-01 | 3.185E-02 | -6.741E-02 | 4.585E-02 | 0 |
| 9 | -1.101 | -3.279E-02 | 1.545E-01 | 1.219E-03 | -3.334E-02 | 2.019E-03 | 0 | 0 |
| 10 | -5.408 | -1.433E-01 | 9.097E-02 | -6.151E-02 | -3.529E-03 | 4.316E-03 | 1.057E-03 | 0 |
| 11 | -25.14 | 9.315E-02 | -5.986E-02 | -7.744E-03 | 7.412E-03 | -4.403E-04 | 4.173E-05 | 0 |
| 12 | -0.5128 | -2.589E-02 | 1.454E-02 | 3.123E-03 | -1.086E-03 | -7.293E-05 | 4.243E-05 | -4.097E-06 |
| 13 | -16.25 | -6.236E-02 | 1.459E-02 | -3.8E-03 | 3.424E-04 | 8.079E-05 | -2.832E-05 | 2.256E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.79 | mm | 0.0463 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.19 | mm | 0.0415 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.9 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.07 | mm | 0.0166 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
