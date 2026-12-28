# Miniature camera lens, 5 elements, 4.27 mm, f/2.4

- lens: US8305697B1/embodiment-2
- source: US8305697B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.4
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.27 mm at f/2.4, with a
half field of 32.9 degrees.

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
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.26 | air | stop |
| 2 | 1.5853 | 0.765 | 1.535 / 56.3 | element 1, asphere |
| 3 | -12.8018 | 0.079 | air | asphere |
| 4 | -9.8159 | 0.25 | 1.633 / 23.4 | element 2, asphere |
| 5 | 6.4403 | 0.571 | air | asphere |
| 6 | -3.0547 | 0.48 | 1.633 / 23.4 | element 3, asphere |
| 7 | -10.5445 | 0.205 | air | asphere |
| 8 | -2.79935 | 0.761 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.93178 | 0.459 | air | asphere |
| 10 | -4.6011 | 0.57 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.81627 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.153 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.96439 | 1.88481E-01 | -1.33111E-01 | 1.14492E-01 | -7.34828E-02 | 3.35452E-02 | -2.00989E-02 |
| 3 | -12.743 | -7.18994E-03 | 5.8048E-02 | -1.86677E-01 | 1.95167E-01 | -1.26863E-01 | 3.49646E-02 |
| 4 | -76.116 | -3.95357E-03 | 1.62868E-02 | 1.25411E-01 | -3.73918E-01 | 3.91886E-01 | -1.23665E-01 |
| 5 | -18.054 | -1.32548E-02 | 8.94602E-02 | -2.11674E-01 | 4.72995E-01 | -5.66713E-01 | 2.9123E-01 |
| 6 | 1 | -2.42877E-01 | -9.36136E-02 | 1.07485E-01 | -3.80119E-02 | -2.14114E-02 | 0 |
| 7 | 1 | -1.63651E-01 | 1.27586E-03 | 7.26913E-02 | -5.72193E-02 | 1.99457E-02 | 0 |
| 8 | 2.80205 | -5.23742E-02 | 1.59265E-01 | -1.68078E-01 | 1.29957E-01 | -6.80654E-02 | 1.6077E-02 |
| 9 | -2.65025 | -1.18345E-01 | 1.31882E-01 | -7.44531E-02 | 2.84052E-02 | -9.76487E-03 | 1.81864E-03 |
| 10 | -12.9159 | 6.89685E-02 | -4.66887E-02 | 1.11175E-02 | -5.89653E-04 | -1.34402E-04 | 1.44732E-05 |
| 11 | -10.5451 | -2.60282E-02 | 8.55299E-03 | -4.25612E-03 | 9.81447E-04 | -1.00996E-04 | 3.61699E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.11 | mm | 0.0489 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.36 | mm | 0.0189 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
