# Miniature camera lens, 5 elements, 3.68 mm, f/2

- lens: US8922909B2/embodiment-4
- source: US8922909B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.68 mm at f/2, with a half
field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.248 | air | stop |
| 2 | 1.847 | 0.526 | 1.544 / 55.9 | element 1, asphere |
| 3 | -50.954 | 0.03 | air | asphere |
| 4 | 2.148 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.319 | 0.34 | air | asphere |
| 6 | -48.887 | 0.539 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.701 | 0.458 | air | asphere |
| 8 | -0.635 | 0.294 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.057 | 0.03 | air | asphere |
| 10 | 1.335 | 1.123 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.25 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.554 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0829 | -9.1391E-03 | -3.9936E-04 | 3.452E-03 | -8.7179E-02 | 2.2756E-01 | -2.3055E-01 | 6.7784E-02 |
| 3 | 0 | 3.7581E-02 | 5.1245E-02 | -4.8719E-02 | -1.7981E-01 | 2.8399E-01 | -2.4277E-01 | 7.7891E-02 |
| 4 | -18.753 | 3.4444E-02 | -2.1882E-02 | -5.0533E-02 | -3.1008E-02 | -7.4777E-02 | 5.8911E-03 | 4.2469E-02 |
| 5 | -6.2538 | 5.918E-02 | -9.5912E-03 | -4.0733E-01 | 1.532E+00 | -2.9676E+00 | 2.6898E+00 | -9.0369E-01 |
| 6 | -1 | -6.3131E-02 | -4.9236E-03 | 5.4422E-03 | -1.3181E-02 | -3.8945E-02 | 2.9359E-01 | -1.8213E-01 |
| 7 | 3.9699 | 1.2672E-04 | -1.4563E-01 | 4.2826E-01 | -6.789E-01 | 6.3172E-01 | -2.2629E-01 | 2.8689E-02 |
| 8 | -3.8803 | -2.4898E-01 | 2.5654E-01 | -4.3146E-02 | -3.4223E-02 | 1.3252E-02 | 2.3847E-02 | -1.6582E-02 |
| 9 | -0.74308 | 9.2494E-02 | 9.6358E-03 | 3.4183E-02 | -2.2157E-03 | -4.716E-03 | -1.5381E-03 | 6.6311E-04 |
| 10 | -15.877 | -1.0634E-01 | 5.2878E-02 | -3.0336E-02 | 1.0604E-02 | -1.5962E-03 | 6.9786E-05 | 8.0575E-07 |
| 11 | -10.475 | -5.1258E-02 | 1.2411E-02 | -3.9218E-03 | 5.5943E-04 | 4.4047E-06 | -1.1802E-05 | 1.021E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.96 | mm | 0.0477 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.23 | mm | 0.0418 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.41 | mm | 0.0273 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.21 | mm | 0.0337 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
