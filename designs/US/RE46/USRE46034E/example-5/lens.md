# Miniature camera lens, 5 elements, 3.871 mm, f/2.8

- lens: USRE46034E/example-5
- source: USRE46034E
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.871
- f_number: 2.8
- half_field_deg: 30.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
7 aspheric surfaces. The focal length is 3.871 mm at f/2.8, with a half field of 30.17 degrees.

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
- Half field: 30.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.393 | 0.5 | 1.6779 / 55.5 | element 1, asphere |
| 3 | -3.334 | 0.3 | 1.66446 / 36 | element 2 |
| 4 | 41.657 | 0.4272 | air |  |
| 5 | -1.904 | 0.264 | 1.585 / 29 | element 3, asphere |
| 6 | -4.245 | 0.6695 | air | asphere |
| 7 | 4.525 | 0.8798 | 1.5247 / 56.2 | element 4, asphere |
| 8 | -1.707 | 0.4993 | air | asphere |
| 9 | -2.515 | 0.3234 | 1.585 / 29 | element 5, asphere |
| 10 | 3.495 | 0.1 | air | asphere |
| 11 | infinity | 0.5 | 1.51633 / 64.12 |  |
| 12 | infinity | 0.5945 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.191111 | -9.435404E-03 | -3.285189E-02 | 3.67207E-02 | -3.270308E-02 |
| 5 | -1.984333 | -1.805977E-02 | -2.675334E-02 | 7.933052E-04 | 1.631158E-02 |
| 6 | -0.5661022 | -1.709355E-02 | -1.717627E-03 | -5.550278E-03 | 4.049249E-03 |
| 7 | -4.220498 | -8.6408444E-03 | -8.170485E-04 | -6.51124E-05 | 2.03359E-05 |
| 8 | 0.03300032 | 1.125967E-01 | -3.672376E-02 | 1.170047E-02 | 3.40999E-04 |
| 9 | 1.781895 | 6.458725E-03 | -5.275346E-02 | 1.858108E-02 | -1.882214E-03 |
| 10 | -0.5273886 | -9.506179E-02 | 6.538888E-03 | -7.519095E-04 | 1.760657E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.871 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
