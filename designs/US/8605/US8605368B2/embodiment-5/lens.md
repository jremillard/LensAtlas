# Miniature camera lens, 5 elements, 2.78 mm, f/2.5

- lens: US8605368B2/embodiment-5
- source: US8605368B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.78
- f_number: 2.5
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.78 mm at f/2.5, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop |
| 2 | 1.09003 | 0.402 | 1.592 / 68.4 | element 1, asphere |
| 3 | 6.0986 | 0.148 | air | asphere |
| 4 | -3.0697 | 0.229 | 1.65 / 21.4 | element 2, asphere |
| 5 | -6.9814 | 0.196 | air | asphere |
| 6 | -26.1828 | 0.22 | 1.65 / 21.4 | element 3, asphere |
| 7 | 11.0791 | 0.157 | air | asphere |
| 8 | -2.76389 | 0.575 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.77158 | 0.297 | air | asphere |
| 10 | -1.95953 | 0.319 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.42009 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.67973 | 4.49696E-01 | -5.98649E-01 | 1.18539E+00 | -2.16258E+00 | -5.10714E-01 | -3.31404E-01 |
| 3 | -2.97689 | -9.12473E-02 | -2.42864E-01 | -1.07963E+00 | 1.21213E+00 | -3.04177E+00 | 2.22908E+00 |
| 4 | -11.588 | 4.568E-02 | -1.80708E-01 | 3.3485E-03 | -2.51159E+00 | 7.92586E+00 | -4.23425E+00 |
| 5 | -1 | 2.01468E-01 | 1.02786E-01 | 2.66699E-01 | -8.79799E-01 | 2.85742E+00 | 5.61982E-01 |
| 6 | -20 | -4.44756E-01 | -2.67851E-01 | 1.2626E+00 | -1.79579E+00 | 2.39354E-01 | -1.78565E-02 |
| 7 | -20 | -3.23311E-01 | -1.19609E-01 | 5.0658E-01 | -2.61507E-01 | 4.31933E-01 | -1.30919E-01 |
| 8 | 2.72635 | 3.50063E-02 | 1.65837E-01 | -8.04301E-01 | 1.52063E+00 | -1.09242E+00 | 2.40971E-01 |
| 9 | -3.57182 | -2.14783E-01 | 4.67673E-01 | -4.3627E-01 | 3.09587E-01 | -1.23383E-01 | 1.2371E-02 |
| 10 | -12.2383 | -1.0475E-01 | -2.85636E-02 | 4.62428E-02 | -4.35087E-03 | -2.08971E-03 | -4.60231E-05 |
| 11 | -15.1834 | -1.17235E-01 | 4.20254E-02 | -2.05621E-02 | 6.85791E-03 | -1.51928E-03 | 1.40055E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.0111 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.63 | mm | 0.069 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.95 | mm | 0.0956 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.46 | mm | 0.0117 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
