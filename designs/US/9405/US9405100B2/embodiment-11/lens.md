# Miniature camera lens, 6 elements, 3.58 mm, f/2.6

- lens: US9405100B2/embodiment-11
- source: US9405100B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
- f_number: 2.6
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.58 mm at f/2.6, with a
half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.784 | 0.388 | 1.535 / 56.3 | element 1, asphere |
| 2 | 9.697 | 0.05 | air | asphere |
| 3 | infinity | 0.235 | air | stop |
| 4 | 34.444 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.88 | 0.191 | air | asphere |
| 6 | 3.11 | 0.43 | 1.535 / 56.3 | element 3, asphere |
| 7 | 5.185 | 0.295 | air | asphere |
| 8 | -3.224 | 0.47 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.191 | 0.131 | air | asphere |
| 10 | -3.69 | 0.694 | 1.614 / 25.6 | element 5, asphere |
| 11 | -4.341 | 0.283 | air | asphere |
| 12 | 2.689 | 0.517 | 1.614 / 25.6 | element 6, asphere |
| 13 | 1.018 | 0.45 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.07647 | 7.1731E-03 | 4.4148E-02 | 5.9718E-02 | -5.2513E-01 | 9.3889E-01 | -6.4751E-01 | 0 |
| 2 | 31.937 | 1.2153E-02 | 6.8468E-02 | -3.991E-01 | 7.2459E-01 | -8.8725E-01 | 2.6447E-01 | 0 |
| 4 | -50 | -2.3455E-02 | 2.4633E-01 | -1.0863E+00 | 2.1056E+00 | -2.6876E+00 | 1.2659E+00 | 0 |
| 5 | -25.519 | -5.4475E-02 | 4.19E-01 | -1.0778E+00 | 1.7171E+00 | -1.7284E+00 | 7.3759E-01 | 0 |
| 6 | -12.297 | -2.3603E-01 | 2.5919E-01 | -4.6874E-01 | 6.1983E-01 | -4.8001E-01 | 1.5835E-01 | 0 |
| 7 | -19.347 | -1.5498E-01 | -4.0139E-02 | 2.297E-02 | -9.105E-03 | -2.9391E-04 | 0 | 0 |
| 8 | -1.4331 | -4.5095E-02 | -9.974E-02 | -1.0534E-02 | 2.5445E-01 | -1.8191E-01 | 3.6895E-02 | 0 |
| 9 | -1 | 8.0598E-02 | -1.8572E-01 | 1.2581E-01 | 2.4461E-02 | -1.9951E-02 | -6.4052E-05 | 0 |
| 10 | -83.901 | -1.6846E-03 | -3.6514E-03 | 5.1537E-04 | -4.5088E-03 | 5.8669E-04 | 0 | 0 |
| 11 | -26.945 | 6.7393E-03 | -6.8024E-03 | -1.7253E-03 | 8.2334E-04 | -5.6815E-05 | 0 | 0 |
| 12 | -34.415 | -1.6535E-01 | -1.3688E-02 | 9.9446E-02 | -7.7462E-02 | 2.7782E-02 | -4.7393E-03 | 3.1108E-04 |
| 13 | -4.3565 | -1.4409E-01 | 7.9199E-02 | -2.9673E-02 | 7.2665E-03 | -1.2029E-03 | 1.2052E-04 | -5.2565E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.02 | mm | 0.0322 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.75 | mm | 0.054 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.56 | mm | 0.108 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -67.37 | mm | 0.539 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.02 | mm | 0.0242 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
