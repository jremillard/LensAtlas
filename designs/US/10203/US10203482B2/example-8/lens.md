# Miniature camera lens, 6 elements, 3.89 mm, f/2.24

- lens: US10203482B2/example-8
- source: US10203482B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.24
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.89 mm at f/2.24, with a half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.266 | air | stop |
| 2 | 1.426 | 0.587 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 5.934 | 0.036 | air | asphere |
| 4 | 7.067 | 0.223 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 3.009 | 0.273 | air | asphere |
| 6 | 5.729 | 0.354 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 8.689 | 0.282 | air | asphere |
| 8 | 16.553 | 0.32 | 1.6391 / 23.25 | element 4, asphere |
| 9 | 10.022 | 0.263 | air | asphere |
| 10 | 18.021 | 0.505 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.336 | 0.055 | air | asphere |
| 12 | -9.729 | 0.508 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.099 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.585 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.9949 | 3.632E-02 | 4.791E-02 | -1.651E-01 | 2.595E-01 | -1.832E-01 | 0 | 0 |
| 3 | 0 | -3.296E-01 | 7.065E-01 | -8.135E-01 | 2.98E-01 | 0 | 0 | 0 |
| 4 | 0 | -3.707E-01 | 9.815E-01 | -1.067E+00 | 3.925E-01 | 5.971E-02 | 0 | 0 |
| 5 | -14.24 | -5.621E-02 | 4.59E-01 | -4.713E-01 | 2.565E-01 | 2.688E-02 | 0 | 0 |
| 6 | 0 | -1.637E-01 | 1.183E-01 | -1.748E-01 | 1.731E-01 | -3.747E-05 | 0 | 0 |
| 7 | 0 | -9.995E-02 | -1.041E-01 | 2.3E-01 | -2.959E-01 | 1.764E-01 | 0 | 0 |
| 8 | 0 | -7.894E-02 | -1.053E-01 | 3.001E-01 | -4.832E-01 | 3.357E-01 | -8.881E-02 | 0 |
| 9 | 0 | -1.144E-01 | -1.465E-02 | 1.013E-01 | -1.381E-01 | 9.738E-02 | -3.325E-02 | 4.218E-03 |
| 10 | 0 | 5.526E-02 | -8.701E-02 | 3.153E-04 | 5.016E-03 | 8.967E-05 | 0 | 0 |
| 11 | -9.015 | 1.327E-01 | -5.089E-02 | -4.242E-02 | 3.217E-02 | -7.607E-03 | 5.869E-04 | 5.27E-06 |
| 12 | 0 | -1.128E-01 | 2.299E-02 | 1.862E-02 | -9.583E-03 | 1.708E-03 | -1.103E-04 | -9.641E-08 |
| 13 | -8.353 | -1.186E-01 | 6.874E-02 | -3.235E-02 | 1.007E-02 | -1.93E-03 | 2.029E-04 | -8.825E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.6 deg | 3.14 | mm | 0.0628 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
