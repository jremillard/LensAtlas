# Miniature camera lens, 5 elements, 3.94 mm, f/2.45

- lens: US8736977B2/embodiment-5
- source: US8736977B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.45
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.94 mm at f/2.45, with a
half field of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.98025 | 0.789 | 1.535 / 56.3 | element 1, asphere |
| 3 | -38.6961 | 0.289 | air | asphere |
| 4 | -3.6567 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | -50 | 0.24 | air | asphere |
| 6 | -64.7668 | 0.319 | 1.544 / 55.9 | element 3, asphere |
| 7 | -37.1425 | 0.306 | air | asphere |
| 8 | -7.4425 | 0.586 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.15985 | 0.137 | air | asphere |
| 10 | -36.0542 | 0.93 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.31128 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.9336 | 3.07126E-02 | -1.89775E-02 | 3.21488E-02 | -4.5648E-02 | 0 | 0 | 0 |
| 3 | -20 | -3.74936E-02 | -8.86817E-02 | 2.14008E-02 | -6.68893E-02 | 0 | 0 | 0 |
| 4 | -10.3934 | -8.89196E-02 | -1.2715E-01 | -7.64281E-02 | 0 | 0 | 0 | 0 |
| 5 | -20 | 3.44919E-03 | -5.80349E-02 | -1.44337E-02 | 0 | 0 | 0 | 0 |
| 6 | 1 | -9.4838E-02 | 8.6065E-02 | -1.46219E-02 | -1.15431E-02 | 0 | 0 | 0 |
| 7 | 1 | -1.05354E-01 | 5.93414E-03 | -4.24012E-03 | 1.59284E-02 | 0 | 0 | 0 |
| 8 | -4.27551 | 6.53859E-02 | -1.1484E-01 | 8.74729E-02 | -4.7713E-02 | 1.06143E-02 | 0 | 0 |
| 9 | -3.46139 | -4.69166E-02 | 3.79035E-02 | 8.02669E-03 | -1.08863E-02 | 7.07963E-03 | -3.23759E-03 | 5.53886E-04 |
| 10 | -20 | -1.22557E-01 | 4.94407E-02 | -5.39386E-03 | 1.04066E-03 | -7.24957E-04 | 1.05818E-04 | 0 |
| 11 | -6.45205 | -6.16826E-02 | 2.12184E-02 | -5.71782E-03 | 8.78713E-04 | -7.05166E-05 | 1.93711E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.55 | mm | 0.0284 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.24 | mm | 0.0499 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 159.39 | mm | 1.28 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.35 | mm | 0.0188 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
