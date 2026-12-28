# Miniature camera lens, 5 elements, 2.51 mm, f/2.78

- lens: US8736984B1/embodiment-7
- source: US8736984B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.51
- f_number: 2.78
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.51 mm at f/2.78, with a
half field of 31.5 degrees.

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
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.014 | air | stop |
| 2 | 1.265 | 0.399 | 1.535 / 55.7 | element 1, asphere |
| 3 | 45.77 | 0.165 | air | asphere |
| 4 | 4.263 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.91 | 0.163 | air | asphere |
| 6 | -3.485 | 0.391 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.632 | 0.03 | air | asphere |
| 8 | -0.727 | 0.555 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.064 | 0.03 | air | asphere |
| 10 | 1 | 0.3 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.496 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.53819 | -2.9203E-02 | -8.1592E-02 | -1.2772E+00 | 2.2724E+00 | -7.8122E+00 | -8.4562E-01 | 0 |
| 3 | 50 | -3.9458E-01 | -5.19E-01 | -8.3925E-01 | 4.3663E-01 | -5.2613E+00 | 9.7616E+00 | 0 |
| 4 | 47.203 | -7.8582E-01 | -1.2756E+00 | 5.8884E-01 | 2.5308E+00 | -2.7473E+01 | 4.6743E+01 | 0 |
| 5 | -1.5981 | -4.2997E-01 | -9.4795E-01 | 2.2248E-01 | 8.8241E+00 | -3.3066E+01 | 3.9771E+01 | 0 |
| 6 | 17.067 | -3.5726E-01 | -9.9407E-01 | 4.9002E+00 | -4.0353E+00 | -9.92E+00 | 4.6887E+01 | -4.4431E+01 |
| 7 | -2.8111 | -5.379E-02 | -7.1375E-01 | 3.2573E+00 | -5.6468E+00 | 4.0775E+00 | 4.5775E+00 | 0 |
| 8 | -4.4204 | 5.8416E-01 | -1.0928E+00 | 4.3839E+00 | -1.8037E+01 | 3.7029E+01 | -3.9769E+01 | 1.7195E+01 |
| 9 | -9.3323 | -1.9105E-01 | 1.7481E+00 | -5.2461E+00 | 8.9466E+00 | -8.2422E+00 | 3.7621E+00 | -6.6463E-01 |
| 10 | -1.5003 | -1.6163E+00 | 3.8352E+00 | -7.8788E+00 | 1.0994E+01 | -8.9358E+00 | 3.6567E+00 | -6.9162E-01 |
| 11 | -3.6872 | -6.7761E-01 | 1.2656E+00 | -1.9819E+00 | 2.0684E+00 | -1.3291E+00 | 4.7313E-01 | -7.1223E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.51 | mm | 0.01 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.63 | mm | 0.045 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.35 | mm | 0.0108 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.04 | mm | 0.0803 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
