# Miniature camera lens, 5 elements, 4.116 mm, f/1.89

- lens: US9823439B2/example-3
- source: US9823439B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.116
- f_number: 1.89
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.116 mm at f/1.89, with a half field of 35.3 degrees.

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
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.355 | air | stop |
| 2 | 1.761 | 0.672 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -23.473 | 0.072 | air | asphere |
| 4 | 12.642 | 0.264 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 2.244 | 0.363 | air | asphere |
| 6 | 5.145 | 0.679 | 1.5346 / 56.16 | element 3, asphere |
| 7 | 11.921 | 0.486 | air | asphere |
| 8 | -11 | 0.517 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -1.299 | 0.337 | air | asphere |
| 10 | -5.6 | 0.416 | 1.5346 / 56.16 | element 5, asphere |
| 11 | 1.484 | 0.227 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.7054 | -8.459E-03 | -1.35E-02 | -4.763E-03 | -1.297E-03 | 1.951E-02 | -1.568E-02 |
| 3 | 0 | -7.177E-02 | 3.202E-01 | -6.204E-01 | 8.088E-01 | -6.098E-01 | 1.774E-01 |
| 4 | 0 | -2.307E-01 | 6.381E-01 | -9.93E-01 | 1.101E+00 | -7.857E-01 | 2.355E-01 |
| 5 | -9.53 | -1.142E-01 | 3.343E-01 | -3.53E-01 | 2.676E-01 | -1.589E-01 | 5.025E-02 |
| 6 | 16.71 | -1.525E-01 | 4.911E-02 | -5.117E-02 | 6.746E-02 | -2.733E-02 | 0 |
| 7 | 0 | -7.901E-02 | 1.855E-03 | -1.749E-02 | 1.546E-02 | 0 | 0 |
| 8 | 0 | 2.852E-02 | -1.802E-03 | -2.316E-02 | 7.417E-03 | -1.358E-03 | 0 |
| 9 | -4.989 | -1.791E-02 | 5.383E-02 | -2.953E-02 | 4.94E-03 | -2.359E-04 | 0 |
| 10 | 0 | -8.61E-02 | 1.479E-02 | 2.929E-03 | -7.563E-04 | 4.008E-05 | 0 |
| 11 | -9.19 | -7.708E-02 | 2.425E-02 | -6.025E-03 | 8.001E-04 | -5.848E-05 | 2.362E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.116 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.3 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
