# Miniature camera lens, 6 elements, 4.27 mm, f/2.2

- lens: US10203482B2/example-3
- source: US10203482B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.2
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.27 mm at f/2.2, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.292 | air | stop |
| 2 | 1.644 | 0.597 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 6.665 | 0.07 | air | asphere |
| 4 | 5.617 | 0.24 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 3 | 0.302 | air | asphere |
| 6 | 6.642 | 0.443 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 19.847 | 0.391 | air | asphere |
| 8 | -5.479 | 0.348 | 1.6391 / 23.25 | element 4, asphere |
| 9 | -24.217 | 0.115 | air | asphere |
| 10 | 8.727 | 0.658 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.193 | 0.02 | air | asphere |
| 12 | -14.37 | 0.586 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 0.998 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.739 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.188E-03 | 2.58E-02 | -8.768E-02 | 1.079E-01 | -5.916E-02 | 0 | 0 |
| 3 | 0 | -2.31E-01 | 4.417E-01 | -4.102E-01 | 1.185E-01 | 0 | 0 | 0 |
| 4 | 0 | -3.349E-01 | 7.641E-01 | -7.308E-01 | 2.754E-01 | -1.219E-02 | 0 | 0 |
| 5 | 0 | -2.019E-01 | 5.213E-01 | -5.256E-01 | 3.002E-01 | -6.153E-02 | 0 | 0 |
| 6 | 0 | -1.631E-01 | 1.347E-01 | -1.761E-01 | 1.891E-01 | -5.94E-02 | 0 | 0 |
| 7 | 0 | -8.677E-02 | -3.464E-02 | 6.17E-02 | -4.243E-02 | 2.314E-02 | 0 | 0 |
| 8 | 0 | -5.25E-02 | 1.319E-02 | -1.139E-02 | -1.164E-02 | 2.115E-02 | -8.495E-03 | 0 |
| 9 | 0 | -1.437E-01 | 1.465E-01 | -1.926E-01 | 1.787E-01 | -9.059E-02 | 2.335E-02 | -2.439E-03 |
| 10 | 0 | -3.447E-03 | -1.445E-02 | -8.533E-03 | 2.448E-03 | 0 | 0 | 0 |
| 11 | -7.972 | 7.333E-02 | -1.335E-02 | -6.953E-03 | -2.396E-03 | 3.25E-03 | -8.502E-04 | 6.994E-05 |
| 12 | 0 | -1.014E-01 | 2.206E-02 | 1.029E-02 | -5.037E-03 | 7.691E-04 | -4.07E-05 | -1.855E-08 |
| 13 | -7.737 | -8.458E-02 | 3.993E-02 | -1.508E-02 | 3.747E-03 | -5.702E-04 | 4.717E-05 | -1.601E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.1 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
