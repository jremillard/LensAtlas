# Miniature camera lens, 5 elements, 3 mm, f/2.28

- lens: US8488259B2/embodiment-4
- source: US8488259B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.28
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.28, with a half
field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.57898 | 0.451 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.918 | -0.006 | air | asphere |
| 3 | infinity | 0.056 | air | stop |
| 4 | 45.8921 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.124 | 0.114 | air | asphere |
| 6 | infinity | 0.208 | air |  |
| 7 | 11.9197 | 0.307 | 1.634 / 23.8 | element 3, asphere |
| 8 | 3.3882 | -0.045 | air | asphere |
| 9 | infinity | 0.197 | air |  |
| 10 | -3.2112 | 0.718 | 1.544 / 55.9 | element 4, asphere |
| 11 | -0.62747 | -0.395 | air | asphere |
| 12 | infinity | 0.503 | air |  |
| 13 | -5.954 | 0.509 | 1.544 / 55.9 | element 5, asphere |
| 14 | 0.89136 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -15.4245 | 4.02512E-01 | -8.61253E-01 | 9.6321E-01 | -3.94422E-01 | -1.04595E+00 | 1.04739E+00 |
| 2 | 0 | -3.38314E-01 | 1.11062E+00 | -2.40209E+00 | 2.99997E+00 | -2.52195E+00 | 1.49388E+00 |
| 4 | 0 | -3.59034E-01 | 1.53828E+00 | -1.93446E+00 | -6.39462E-01 | 5.45735E+00 | -4.51671E+00 |
| 5 | 13.1625 | -2.53431E-01 | 5.05667E-01 | 8.87285E-02 | -2.00616E+00 | 3.23732E+00 | -1.14527E+00 |
| 7 | 0 | -5.98183E-01 | 2.63983E-01 | -1.52735E+00 | 3.31222E+00 | -1.93463E+00 | 0 |
| 8 | 0 | -4.24339E-01 | 4.92056E-01 | -9.1191E-01 | 1.17653E+00 | -5.66121E-01 | 0 |
| 10 | -91.6272 | -4.12092E-01 | 9.4193E-01 | -1.25946E+00 | 1.17911E+00 | -5.43741E-01 | 4.70324E-02 |
| 11 | -2.81067 | -3.4912E-01 | 3.77913E-01 | -4.67597E-01 | 5.23707E-01 | -1.82901E-01 | 0 |
| 13 | 0 | -1.32404E-01 | 8.54605E-02 | 1.18747E-02 | -5.46705E-02 | 3.09203E-02 | -5.36876E-03 |
| 14 | -7.85544 | -1.70538E-01 | 1.24811E-01 | -6.84417E-02 | 2.3041E-02 | -4.36967E-03 | 3.56225E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.16 | mm | 0.0573 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.57 | mm | 0.0606 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
