# Miniature camera lens, 6 elements, 3.63 mm, f/2.2

- lens: US9268116B2/embodiment-11
- source: US9268116B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.63 mm at f/2.2, with a
half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.211 | air | stop |
| 2 | 1.535 | 0.509 | 1.544 / 55.9 | element 1, asphere |
| 3 | -18.728 | 0.07 | air | asphere |
| 4 | -4.747 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 40.277 | 0.401 | air | asphere |
| 6 | 13.653 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | 5.727 | 0.107 | air | asphere |
| 8 | -4.49 | 0.395 | 1.544 / 55.9 | element 4, asphere |
| 9 | -7.238 | 0.051 | air | asphere |
| 10 | 166.683 | 0.774 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.041 | 0.315 | air | asphere |
| 12 | -3.779 | 0.398 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.199 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.0836 | 1.3264E-01 | -8.2477E-02 | 2.1026E-01 | -6.8917E-01 | 9.2126E-01 | -5.1198E-01 |
| 3 | -1 | -6.671E-02 | 1.1914E-01 | -8.4909E-02 | -3.7192E-01 | 6.5441E-01 | -2.9644E-01 |
| 4 | -12.18 | -2.9006E-02 | 1.7014E-01 | 2.0773E-01 | -1.318E+00 | 1.8725E+00 | -7.8971E-01 |
| 5 | -1 | -2.4325E-02 | 1.4864E-01 | -1.6329E-01 | -8.8726E-02 | 1.7547E-01 | -7.4911E-02 |
| 6 | -20 | -4.1986E-01 | 4.7442E-02 | -3.9588E-01 | 6.8222E-01 | -3.7305E-01 | -7.7146E-05 |
| 7 | -20 | -2.7447E-01 | -2.9121E-02 | 7.9085E-02 | 7.8569E-02 | -2.4674E-02 | -4.1779E-03 |
| 8 | 1.8661 | 1.1675E-02 | 1.6428E-02 | 1.1069E-02 | -3.0061E-03 | 3.0621E-03 | -1.1898E-03 |
| 9 | -20 | -3.2791E-02 | -3.1137E-02 | -6.4796E-03 | 3.8485E-03 | 4.5398E-03 | 9.1337E-04 |
| 10 | 0 | 6.1515E-02 | -2.6721E-03 | -1.2863E-01 | 1.3431E-01 | -6.4235E-02 | 1.1946E-02 |
| 11 | -4.7672 | -2.6425E-02 | 1.6094E-01 | -1.1059E-01 | 3.2643E-02 | -4.5294E-03 | 2.3416E-04 |
| 12 | -24.415 | -4.4936E-02 | -2.6758E-02 | 2.5507E-02 | -7.4051E-03 | 9.5983E-04 | -4.4722E-05 |
| 13 | -8.1375 | -6.3158E-02 | 2.1776E-02 | -6.7714E-03 | 1.3129E-03 | -1.6626E-04 | 1.0172E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.62 | mm | 0.053 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.6 | mm | 0.125 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.9 | mm | 0.183 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.9 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.66 | mm | 0.0133 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
