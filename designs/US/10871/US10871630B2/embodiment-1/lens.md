# Miniature camera lens, 6 elements, 4.359 mm, f/2

- lens: US10871630B2/embodiment-1
- source: US10871630B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.359
- f_number: 2
- half_field_deg: 38.855
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.359 mm at f/2, with a half field of
38.855 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.241 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.855 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.012 | 0.345 | 1.6073 / 38 | element 1, asphere |
| 2 | 4.218 | 0.061 | air | asphere |
| 3 | 4.302 | 0.649 | 1.5422 / 55.9 | element 2, asphere |
| 4 | 13.679 | 0.042 | air | asphere |
| 5 | 4.941 | 0.229 | 1.6411 / 23.5 | element 3, asphere |
| 6 | 2.5 | 0.226 | air | asphere |
| 7 | 7.583 | 0.527 | 1.5208 / 55.8 | element 4, asphere |
| 8 | -16.255 | 0.452 | air | asphere |
| 9 | -3.725 | 0.437 | 1.7098 / 21.4 | element 5, asphere |
| 10 | -8.612 | 0.08 | air | asphere |
| 11 | 1.702 | 1.119 | 1.5299 / 55.7 | element 6, asphere |
| 12 | 1.395 | 0.466 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.017693 | -1.5755153E-02 | -5.619936E-03 | -1.7366613E-02 | 1.3579681E-02 | -8.916195E-03 | 5.161853E-03 | -1.81E-03 |
| 2 | 8.2647 | -1.8521324E-02 | -4.9796228E-02 | 3.2663229E-02 | 3.691312E-03 | -1.2750419E-02 | 4.594313E-03 | -1.410178E-03 |
| 3 | 4.0097 | 2.2433871E-02 | -2.9935749E-02 | 1.1907488E-02 | 4.1732918E-02 | -2.7786513E-02 | -1.459045E-03 | 1.729615E-03 |
| 4 | -367.39 | -2.8602589E-02 | 1.4407165E-02 | -1.3679632E-01 | 7.018318E-02 | 1.5716381E-02 | -1.3011494E-02 | 8.78518E-04 |
| 5 | -0.90569 | -1.29209E-01 | -2.749979E-03 | -3.9671581E-02 | -3.4356267E-02 | 8.6577158E-02 | -3.1362133E-02 | 1.923009E-03 |
| 6 | -10.304 | -1.7322692E-02 | 4.2563758E-02 | -1.2734331E-01 | 1.9656843E-01 | -1.2992349E-01 | 3.2383609E-02 | 7.76349E-04 |
| 7 | -102.81 | 5.163059E-03 | -1.4196842E-02 | 6.9794768E-02 | -5.6917656E-02 | -3.546936E-03 | 2.43E-02 | -9.16E-03 |
| 8 | -340.48 | -5.028303E-03 | -7.834237E-02 | 1.2495106E-01 | -9.7215508E-02 | 4.2306349E-02 | -6.65E-03 | -2.28E-04 |
| 9 | -32.712 | 1.3700483E-01 | -2.898899E-01 | 3.943106E-01 | -4.3845423E-01 | 3.05E-01 | -1.16E-01 | 1.77E-02 |
| 10 | -18.369 | -9.1973102E-02 | 2.1114286E-01 | -2.6301251E-01 | 1.74E-01 | -6.53E-02 | 1.27E-02 | -9.86E-04 |
| 11 | -16.108 | -9.1973102E-02 | 3.1350515E-02 | -3.239156E-03 | 2.08336E-05 | 4.23233E-05 | 2.18E-06 | -9.43E-07 |
| 12 | -5.062 | -1.3601557E-01 | 1.5638722E-02 | -2.691807E-03 | 1.83E-04 | 3E-06 | -6.16E-07 | -8.18E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.359 | mm | 0.0174 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.091973102), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
