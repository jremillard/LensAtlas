# Miniature camera lens, 6 elements, 3.83 mm, f/2.15

- lens: US10203482B2/example-6
- source: US10203482B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.15
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.83 mm at f/2.15, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.265 | air | stop |
| 2 | 1.444 | 0.58 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 4.908 | 0.028 | air | asphere |
| 4 | 5.747 | 0.223 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.904 | 0.253 | air | asphere |
| 6 | 4.224 | 0.36 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 5.604 | 0.283 | air | asphere |
| 8 | 6.573 | 0.32 | 1.6391 / 23.25 | element 4, asphere |
| 9 | 4.232 | 0.248 | air | asphere |
| 10 | 12.36 | 0.534 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.34 | 0.102 | air | asphere |
| 12 | -15.883 | 0.508 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.116 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.552 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.03 | 3.317E-02 | 4.506E-02 | -1.365E-01 | 1.982E-01 | -1.452E-01 | 0 | 0 |
| 3 | 0 | -3.693E-01 | 8.164E-01 | -9.819E-01 | 3.965E-01 | 0 | 0 | 0 |
| 4 | 0 | -4.006E-01 | 1.113E+00 | -1.381E+00 | 7.323E-01 | -6.486E-02 | 0 | 0 |
| 5 | -25 | 1.238E-02 | 3.578E-01 | -4.76E-01 | 3.644E-01 | -3.459E-02 | 0 | 0 |
| 6 | 0 | -1.199E-01 | -7.253E-02 | 4.698E-01 | -1.07E+00 | 1.054E+00 | -3.225E-01 | 0 |
| 7 | 0 | -1.295E-01 | 1.416E-01 | -4.336E-01 | 6.745E-01 | -6.075E-01 | 2.478E-01 | 0 |
| 8 | 0 | -1.908E-01 | 1.087E-01 | 2.771E-02 | -2.129E-01 | 1.886E-01 | -6.522E-02 | 0 |
| 9 | 0 | -2.13E-01 | 1.111E-01 | -2.788E-02 | -3.66E-02 | 5.533E-02 | -2.829E-02 | 4.795E-03 |
| 10 | 0 | 8.072E-02 | -9.364E-02 | 8.791E-03 | 1.013E-03 | 0 | 0 | 0 |
| 11 | -9.688 | 9.241E-02 | 7.874E-02 | -1.948E-01 | 1.345E-01 | -4.859E-02 | 9.371E-03 | -7.531E-04 |
| 12 | 0 | -8.973E-02 | -2.778E-02 | 4.702E-02 | -1.663E-02 | 2.509E-03 | -1.417E-04 | -2.68E-07 |
| 13 | -8.347 | -8.92E-02 | 2.903E-02 | -7.062E-03 | 1.007E-03 | -7.062E-05 | 1.763E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.14 | mm | 0.0628 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
