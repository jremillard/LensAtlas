# Miniature camera lens, 5 elements, 3.65 mm, f/2

- lens: US9001435B2/embodiment-7
- source: US9001435B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.65 mm at f/2, with a half
field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.335 | air | stop |
| 2 | 1.36 | 0.651 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.128 | 0.052 | air | asphere |
| 4 | -13.428 | 0.232 | 1.639 / 23.5 | element 2, asphere |
| 5 | 8.355 | 0.414 | air | asphere |
| 6 | -12.759 | 0.278 | 1.64 / 23.3 | element 3, asphere |
| 7 | 17.857 | 0.268 | air | asphere |
| 8 | 28.323 | 0.402 | 1.64 / 23.3 | element 4, asphere |
| 9 | 81.301 | 0.107 | air | asphere |
| 10 | 1.827 | 0.945 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.5 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.099122 | -4.2249E-02 | 1.7452E-01 | -4.5621E-01 | 5.6813E-01 | -3.0068E-01 | 6.5859E-03 | 0 |
| 3 | 5 | -3.7444E-02 | -2.2847E-01 | 1.1928E+00 | -2.3574E+00 | 1.9735E+00 | -6.3081E-01 | 0 |
| 4 | -10 | -1.5358E-02 | 1.4991E-03 | 7.8695E-01 | -1.9761E+00 | 1.8263E+00 | -5.6829E-01 | 0 |
| 5 | -0.037699 | 2.8688E-02 | 2.1101E-01 | -1.2676E-01 | -3.8151E-02 | -6.9743E-02 | 2.7078E-01 | 0 |
| 6 | 5 | -2.7344E-01 | -1.4421E-02 | -2.2176E-01 | 3.0463E+00 | -8.7135E+00 | 1.0096E+01 | -4.1658E+00 |
| 7 | -29.3 | -2.4311E-01 | 3.1768E-02 | -8.3165E-01 | 3.0122E+00 | -4.566E+00 | 3.3056E+00 | -8.9853E-01 |
| 8 | -1.2737 | 3.486E-01 | -8.3901E-01 | 8.5896E-01 | -6.3017E-01 | 2.6739E-01 | -5.4179E-02 | 4.8403E-03 |
| 9 | -10 | 1.5067E-01 | -2.3056E-01 | 1.3261E-01 | -5.7555E-02 | 2.0305E-02 | -4.2753E-03 | 3.51E-04 |
| 10 | -3.2135 | -3.6732E-01 | 2.5417E-01 | -1.017E-01 | 2.608E-02 | -4.1745E-03 | 3.7793E-04 | -1.4817E-05 |
| 11 | -3.7366 | -1.8318E-01 | 1.1152E-01 | -5.4709E-02 | 1.761E-02 | -3.3634E-03 | 3.4201E-04 | -1.4198E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.03 | mm | 0.0642 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.59 | mm | 0.0927 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 67.74 | mm | 0.542 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 323419.38 | mm | 2590 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 14650.5): element with practically no power (printed
  323419, calc about 14700); value meaningless at table precision.
