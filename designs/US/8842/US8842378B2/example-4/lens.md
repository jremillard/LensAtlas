# Miniature camera lens, 4 elements, 4.654 mm, f/2.85

- lens: US8842378B2/example-4
- source: US8842378B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.654
- f_number: 2.85
- half_field_deg: 31.68
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 4.654 mm at f/2.85, with a half field of 31.68 degrees.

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
- Half field: 31.68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.695 | 0.6338 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -3.839 | 0.08 | air | asphere |
| 4 | -2.363 | 0.3089 | 1.585 / 29 | element 2 |
| 5 | -106.518 | 1.0497 | air |  |
| 6 | -1.593 | 0.6699 | 1.585 / 29 | element 3, asphere |
| 7 | -1.892 | 0.05 | air | asphere |
| 8 | 1.358 | 0.5015 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 1.161 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 0.9961 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.4198477 | 1.181523E-03 | -6.495178E-02 | 1.363026E-01 | -1.374222E-01 | 0 | 0 | 0 |
| 3 | -12.97813 | -4.268352E-02 | -4.601343E-02 | 7.908415E-02 | -9.983359E-02 | 0 | 0 | 0 |
| 6 | -4.565055 | -1.221993E-01 | 1.937259E-02 | -9.214001E-02 | -1.103217E-01 | 4.127733E-02 | 9.204231E-02 | -8.70976E-02 |
| 7 | -0.01343932 | 7.209626E-03 | 2.324196E-02 | -2.653377E-02 | 2.9676E-03 | 1.794455E-03 | -1.748302E-04 | 1.351646E-04 |
| 8 | -1.949071 | -1.509605E-01 | 3.938322E-02 | -3.884382E-04 | -1.294363E-03 | -5.706405E-05 | 2.970576E-05 | -2.176238E-07 |
| 9 | -2.201525 | -1.448507E-01 | 3.944284E-02 | -3.444687E-03 | -5.280442E-04 | 4.557904E-05 | 1.223691E-05 | -1.966983E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.654 | mm | 0.0186 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
