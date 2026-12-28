# Miniature camera lens, 5 elements, 4.28 mm, f/2.6

- lens: US8488259B2/embodiment-5
- source: US8488259B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.6
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.28 mm at f/2.6, with a
half field of 33.6 degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.209 | air | stop |
| 2 | 1.54888 | 0.737 | 1.544 / 55.9 | element 1, asphere |
| 3 | -55.5556 | -0.018 | air | asphere |
| 4 | infinity | 0.116 | air |  |
| 5 | -23.8958 | 0.26 | 1.634 / 23.8 | element 2, asphere |
| 6 | 4.0821 | 0.164 | air | asphere |
| 7 | infinity | 0.299 | air |  |
| 8 | -7.0863 | 0.405 | 1.634 / 23.8 | element 3, asphere |
| 9 | -11.539 | -0.204 | air | asphere |
| 10 | infinity | 0.41 | air |  |
| 11 | -2.16433 | 0.695 | 1.544 / 55.9 | element 4, asphere |
| 12 | -0.7705 | -0.585 | air | asphere |
| 13 | infinity | 0.821 | air |  |
| 14 | -3.2807 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 15 | 1.42585 | 0.855 | air | asphere |
| 16 | infinity | 0.145 | 1.517 / 64.2 |  |
| 17 | infinity | 0.527 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.27378 | 2.03368E-01 | -1.81867E-01 | 1.8769E-01 | -1.89591E-01 | 1.23558E-01 | -6.30006E-02 |
| 3 | -50 | -4.2889E-02 | 7.27402E-03 | -1.33616E-01 | -3.57697E-02 | 2.80516E-01 | -1.84114E-01 |
| 5 | -20 | 1.16103E-02 | 2.45577E-02 | -3.90666E-02 | -4.0182E-01 | 8.68558E-01 | -4.54092E-01 |
| 6 | -0.656159 | 6.00484E-02 | 1.06047E-02 | 1.02386E-01 | -3.76706E-01 | 4.68421E-01 | -1.41967E-01 |
| 8 | -4.64443 | -1.34227E-01 | -1.61895E-01 | 2.45441E-01 | -2.54399E-01 | 5.03023E-02 | 0 |
| 9 | -0.539004 | -9.89189E-02 | -7.02371E-02 | 9.61757E-02 | -4.95296E-02 | 1.76912E-02 | 0 |
| 11 | 1.38391 | -5.76502E-02 | 1.59198E-01 | -1.65792E-01 | 1.86402E-01 | -9.96821E-02 | 1.97243E-02 |
| 12 | -3.14329 | -1.59077E-01 | 1.5694E-01 | -8.43189E-02 | 4.14531E-02 | -1.09912E-02 | 7.70059E-04 |
| 14 | -46.623 | -3.97001E-03 | -2.56104E-02 | 9.43227E-03 | -4.04448E-04 | -1.85825E-04 | 1.77145E-05 |
| 15 | -13.26 | -5.99998E-02 | 1.45555E-02 | -4.32403E-03 | 9.74873E-04 | -1.43984E-04 | 1.01375E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -30.02 | mm | 0.24 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.81 | mm | 0.0145 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
