# Miniature camera lens, 5 elements, 2.82 mm, f/2

- lens: US8810921B1/embodiment-2
- source: US8810921B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.82 mm at f/2, with a half field of
38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.581 | 0.326 | 1.565 / 56.5 | element 1, asphere |
| 3 | 1.73 | 0.119 | air | asphere |
| 4 | 1.546 | 0.365 | 1.565 / 56.5 | element 2, asphere |
| 5 | 6.734 | 0.385 | air | asphere |
| 6 | -2.286 | 0.34 | 1.639 / 23.5 | element 3, asphere |
| 7 | -100 | 0.089 | air | asphere |
| 8 | -3.248 | 0.686 | 1.535 / 55.7 | element 4, asphere |
| 9 | -0.757 | 0.03 | air | asphere |
| 10 | 1.519 | 0.45 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.654 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.44 | 2.0712E-01 | 3.6022E-02 | -3.1912E+00 | 1.6162E+01 | -4.2613E+01 | 5.7294E+01 | -3.1203E+01 |
| 3 | -4.3741 | -2.0854E-01 | -5.4411E-01 | 3.0374E+00 | -1.0392E+01 | 1.7075E+01 | -1.1527E+01 | 1.5444E+00 |
| 4 | -2.6811 | -1.9881E-01 | -4.5914E-01 | 2.0855E+00 | -9.1799E+00 | 1.8178E+01 | -1.3704E+01 | 2.8006E+00 |
| 5 | -30 | -1.2865E-01 | -4.0262E-01 | 8.1983E-01 | -4.151E+00 | 1.1192E+01 | -1.1994E+01 | 4.6723E+00 |
| 6 | -7.2881 | -4.0182E-01 | -7.0904E-01 | 2.5204E+00 | -8.5171E+00 | 2.3133E+01 | -2.8987E+01 | 1.2992E+01 |
| 7 | 5 | -1.3876E-01 | 6.3492E-01 | -4.0397E+00 | 9.0307E+00 | -9.2313E+00 | 4.4713E+00 | -8.3938E-01 |
| 8 | 0.36406 | 1.4555E-01 | 1.1014E+00 | -6.3129E+00 | 1.3234E+01 | -1.3681E+01 | 7.0977E+00 | -1.4928E+00 |
| 9 | -3.3924 | -3.0319E-01 | 4.7908E-01 | -4.8775E-01 | 1.4841E-01 | 3.6668E-01 | -3.4095E-01 | 8.1853E-02 |
| 10 | -0.35027 | -4.4184E-01 | 3.1468E-01 | -1.6451E-01 | 6.4034E-02 | -1.9942E-02 | 4.1909E-03 | -4.1165E-04 |
| 11 | -4.0049 | -2.1293E-01 | 1.7486E-01 | -1.0856E-01 | 4.5946E-02 | -1.244E-02 | 1.8901E-03 | -1.2052E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.12 | mm | 0.145 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.67 | mm | 0.0294 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.68 | mm | 0.0134 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
