# Miniature camera lens, 3 elements, 2.778 mm, f/2.78

- lens: US8427759B2/example-1
- source: US8427759B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.778
- f_number: 2.78
- half_field_deg: 32.21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.778 mm at f/2.78, with a half field of 32.21 degrees.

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
- Half field: 32.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0101 | air | stop |
| 2 | 0.991 | 0.4377 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 11.252 | 0.2 | air | asphere |
| 4 | -1.888 | 0.2995 | 1.6142 / 26 | element 2, asphere |
| 5 | 12.583 | 0.43 | air | asphere |
| 6 | 1.256 | 0.6616 | 1.5247 / 56.2 | element 3, asphere |
| 7 | 2.003 | 0.35 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.2 |  |
| 9 | infinity | 0.5936 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 7.32863E-02 | -2.929952E-01 | 9.756204E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | -1.402649E-01 | 8.559119E-01 | -1.002302E+00 | 0 | 0 | 0 | 0 |
| 4 | 0 | -6.915185E-01 | 5.621113E+00 | -1.574395E+01 | 1.659025E+01 | -1.707965E+00 | 0 | 0 |
| 5 | 0 | -6.135715E-01 | 4.249213E+00 | -9.38055E+00 | 1.078944E+01 | -3.227468E+00 | 0 | 0 |
| 6 | -9.002869 | -7.304172E-02 | -3.563316E-01 | 1.145037E+00 | -1.886568E+00 | 1.74835E+00 | -8.718579E-01 | 1.812686E-01 |
| 7 | -1.563085 | -2.460672E-01 | 9.489244E-02 | -1.609943E-02 | -3.619836E-02 | 2.63837E-02 | -5.759371E-03 | -3.783857E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.778 | mm | 0.0111 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
