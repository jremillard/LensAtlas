# Miniature camera lens, 5 elements, 3.63 mm, f/2.08

- lens: US8717687B2/embodiment-13
- source: US8717687B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.08
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 3.63 mm at f/2.08, with a half field of 38
degrees.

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
| 1 | infinity | -0.197 | air | stop |
| 2 | 1.79671 | 0.439 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.1496 | 0.164 | air | asphere |
| 4 | 4.8503 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.13388 | 0.273 | air | asphere |
| 6 | 3.9947 | 0.459 | 1.544 / 55.9 | element 3, asphere |
| 7 | 28.6677 | 0.565 | air | asphere |
| 8 | -4.2246 | 0.602 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.77002 | 0.12 | air | asphere |
| 10 | -3.5884 | 0.481 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.98604 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.70206 | -3.35138E-02 | 4.84306E-02 | -1.33634E-01 | 1.33621E-01 | -6.5907E-02 | 2.29124E-04 |
| 3 | -1 | -4.09218E-02 | 6.67691E-02 | -4.94156E-02 | -1.21779E-01 | 2.47219E-01 | -1.43344E-01 |
| 4 | -1.18173 | -1.54228E-01 | 3.2335E-01 | -3.8183E-01 | 2.02706E-01 | 2.36016E-02 | -5.96943E-02 |
| 5 | 0.943766 | -1.82302E-01 | 3.04325E-01 | -2.39025E-01 | 4.33557E-02 | 7.37015E-02 | -4.46568E-02 |
| 6 | -11.3342 | -1.12473E-01 | 1.06037E-01 | -1.89577E-01 | 2.0099E-01 | -8.75829E-02 | 1.24009E-02 |
| 7 | -1 | -7.79088E-02 | -1.2045E-03 | -1.9137E-02 | -1.33564E-02 | 1.34586E-02 | -1.12414E-03 |
| 8 | -1 | -6.82607E-02 | 3.89483E-02 | -1.52843E-02 | -9.32455E-03 | 4.17102E-04 | 2.55788E-04 |
| 9 | -3.55942 | -1.13586E-01 | 7.60588E-02 | -3.65916E-02 | 1.73638E-02 | -4.3545E-03 | 4.4907E-04 |
| 10 | -35.015 | -3.86158E-02 | -3.41938E-02 | 2.35716E-02 | -4.73971E-03 | 3.09165E-04 | 2.80743E-06 |
| 11 | -8.04447 | -6.24409E-02 | 1.71128E-02 | -4.26117E-03 | 5.65201E-04 | -3.05712E-05 | -2.10732E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.87 | mm | 0.031 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.47 | mm | 0.0678 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.4 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
