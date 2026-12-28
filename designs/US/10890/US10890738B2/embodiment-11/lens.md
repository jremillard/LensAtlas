# Miniature camera lens, 5 elements, 5.55 mm, f/2.53

- lens: US10890738B2/embodiment-11
- source: US10890738B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 2.53
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.55 mm at f/2.53, with a half field of 22.3 degrees.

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
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.526 | air | stop |
| 2 | 1.335 | 0.623 | 1.58 / 59 | element 1, asphere |
| 3 | 4.18 | 0.073 | air | asphere |
| 4 | 8.21 | 0.151 | 1.71 / 16.6 | element 2, asphere |
| 5 | 8.965 | 0.495 | air | asphere |
| 6 | infinity | 0.084 | air |  |
| 7 | -2.726 | 0.177 | 1.71 / 16.6 | element 3, asphere |
| 8 | -17.306 | 1.271 | air | asphere |
| 9 | -7.896 | 0.554 | 1.71 / 16.6 | element 4, asphere |
| 10 | -2.685 | 0.082 | air | asphere |
| 11 | -2.106 | 0.2 | 1.58 / 59 | element 5, asphere |
| 12 | -22.972 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0471 | -8.8625E-03 | 2.7447E-02 | -9.2886E-02 | 1.6449E-01 | -1.9694E-01 | 1.1802E-01 | -3.2265E-02 |
| 3 | 0 | -6.4469E-02 | 3.9057E-01 | -7.588E-01 | 6.9336E-01 | -3.444E-01 | 7.4453E-02 | 0 |
| 4 | 0 | -6.2768E-02 | 7.369E-01 | -1.506E+00 | 1.965E+00 | -1.3453E+00 | 3.548E-01 | 0 |
| 5 | 81.463 | -7.2559E-03 | 5.0084E-01 | -1.0294E+00 | 1.5507E+00 | -9.3704E-01 | 2.4094E-02 | 0 |
| 7 | -25.836 | 1.3192E-01 | 1.8149E-01 | -8.7575E-01 | 1.2699E+00 | -9.8569E-01 | 0 | 0 |
| 8 | 0 | 3.4561E-01 | 1.3976E-01 | -1.1053E+00 | 2.6909E+00 | -3.4919E+00 | 1.7307E+00 | 0 |
| 9 | -41.415 | 1.2649E-03 | -9.2781E-02 | 5.4449E-02 | -1.3061E-03 | -1.1733E-02 | 6.3417E-03 | -1.1214E-03 |
| 10 | -0.78349 | 7.9727E-02 | -2.4768E-01 | 2.435E-01 | -1.1204E-01 | 1.2096E-02 | 6.7742E-03 | -1.5595E-03 |
| 11 | -1 | -1.3576E-01 | 1.787E-01 | -2.3827E-02 | -9.0858E-02 | 7.778E-02 | -3.1853E-02 | 7.2053E-03 |
| 12 | 0 | -2.4868E-01 | 4.0617E-01 | -3.4732E-01 | 1.7419E-01 | -5.4075E-02 | 1.0123E-02 | -1.0474E-03 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | -7.0133E-04 |
| 12 | 4.7083E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 126.8 | mm | 1.01 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.58 | mm | 0.0366 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.49 | mm | 0.0439 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
