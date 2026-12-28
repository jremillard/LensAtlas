# Miniature camera lens, 6 elements, 4.41 mm, f/2.05

- lens: US9977222B2/embodiment-4
- source: US9977222B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 2.05
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.41 mm at f/2.05, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.398 | air | stop |
| 2 | 1.615 | 0.703 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.727 | 0.074 | air | asphere |
| 4 | 7.546 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.414 | 0.271 | air | asphere |
| 6 | 5.093 | 0.501 | 1.544 / 55.9 | element 3, asphere |
| 7 | 121.295 | 0.362 | air | asphere |
| 8 | -2.163 | 0.32 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.342 | 0.135 | air | asphere |
| 10 | 3.572 | 0.428 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.415 | 0.249 | air | asphere |
| 12 | 2.473 | 0.74 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.862 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.067354 | 3.9372E-03 | -2.1478E-02 | 1.0034E-01 | -1.9244E-01 | 1.7135E-01 | -6.0594E-02 | 0 |
| 3 | -88.418 | -1.6653E-01 | 4.5652E-01 | -7.3029E-01 | 7.451E-01 | -4.641E-01 | 1.1821E-01 | 0 |
| 4 | -61.855 | -3.0857E-01 | 8.5635E-01 | -1.3785E+00 | 1.4516E+00 | -9.1552E-01 | 2.4775E-01 | 0 |
| 5 | -25.191 | -2.2753E-02 | 2.6271E-01 | -5.0872E-01 | 6.997E-01 | -5.5546E-01 | 1.9143E-01 | 0 |
| 6 | -74.64 | -3.9949E-02 | -4.4246E-02 | -1.6791E-02 | 1.2727E-01 | -1.9226E-01 | 9.5371E-02 | 0 |
| 7 | 9.198 | -3.3727E-02 | -9.0607E-02 | 2.6788E-01 | -6.1762E-01 | 7.7399E-01 | -5.0518E-01 | 1.3532E-01 |
| 8 | -0.81106 | 7.4034E-02 | -1.1351E-01 | 8.8873E-02 | -1.3483E-02 | -2.1893E-02 | 4.145E-03 | 0 |
| 9 | -11.781 | -2.5869E-02 | -1.1653E-01 | 1.5834E-01 | -6.7795E-02 | 7.2212E-03 | 8.5537E-04 | 0 |
| 10 | -54.716 | 8.5552E-02 | -2.4202E-01 | 1.7106E-01 | -6.841E-02 | 9.2972E-03 | 5.1002E-04 | 0 |
| 11 | -35.016 | 2.1713E-02 | -7.5796E-02 | 4.5618E-02 | -1.6163E-02 | 3.0602E-03 | -2.2932E-04 | 0 |
| 12 | -1.7726 | -3.1939E-01 | 1.7658E-01 | -5.4513E-02 | 1.0355E-02 | -1.1941E-03 | 7.6834E-05 | -2.1202E-06 |
| 13 | -0.79257 | -2.1291E-01 | 9.089E-02 | -3.0083E-02 | 6.723E-03 | -9.2615E-04 | 6.9551E-05 | -2.1528E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.66 | mm | 0.0453 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.75 | mm | 0.078 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -146.38 | mm | 1.17 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.76 | mm | 0.126 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -24.42 | mm | 0.195 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
