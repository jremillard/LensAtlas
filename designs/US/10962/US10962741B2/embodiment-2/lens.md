# Miniature camera lens, 6 elements, 3.666 mm, f/2.1

- lens: US10962741B2/embodiment-2
- source: US10962741B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.666
- f_number: 2.1
- half_field_deg: 38.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.666 mm at f/2.1, with a half field of
38.85 degrees.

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
- Half field: 38.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.823 | 0.215 | 1.9229 / 18.9 | 1 in the patent, element 1, asphere |
| 3 | 1.395 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.471 | 0.515 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 5.487 | 0.108 | air | 4 in the patent, asphere |
| 6 | 1.873 | 0.236 | 1.618 / 63.33 | 5 in the patent, element 3, asphere |
| 7 | 2.671 | 0.422 | air | 6 in the patent, asphere |
| 8 | -3.964 | 0.351 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.365 | 0.365 | air | 8 in the patent, asphere |
| 10 | -0.888 | 0.251 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -1.11 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.84 | 1.028 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.337 | 0.828 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.52892 | -1.0761E-01 | 5.0748E-02 | -6.6355E-02 | -1.0742E-02 | 2.3954E-02 | 7.7442E-02 | -6.7699E-02 |
| 3 | -2.396 | -1.3369E-01 | 1.8162E-01 | -9.903E-02 | -3.114E-01 | 2.1148E-01 | 5.6502E-01 | -4.9903E-01 |
| 4 | 1.0776 | -2.1411E-01 | 2.5848E-01 | -2.7198E-01 | -1.8383E-01 | 2.207E-01 | 2.7605E-01 | -2.8995E-01 |
| 5 | -160 | -1.2651E-01 | 4.9515E-02 | 3.8697E-03 | -2.0948E-02 | -5.267E-02 | -8.2905E-02 | 1.998E-01 |
| 6 | -3.3552 | -1.8702E-01 | 1.7122E-02 | -5.1927E-02 | 4.9569E-02 | -1.4459E-02 | -8.253E-02 | 1.2865E-01 |
| 7 | 0.3514 | -7.376E-02 | -1.3634E-01 | 4.0985E-02 | 8.6486E-02 | -7.8045E-02 | -1.0202E-01 | 8.6256E-02 |
| 8 | 0 | -2.0155E-01 | 1.7129E-02 | -1.0356E-01 | -3.9043E-02 | 5.2718E-02 | 9.6188E-02 | -7.1476E-02 |
| 9 | 3.5871 | -1.6362E-01 | 2.6033E-02 | 2.9276E-02 | -2.5072E-02 | -5.8009E-05 | 1.8232E-02 | 3.7698E-02 |
| 10 | -4.923 | -8.6414E-02 | -1.6205E-02 | -1.3619E-02 | 1.493E-02 | 3.9321E-03 | -4.3716E-03 | -1.5919E-03 |
| 11 | -4.0237 | -2.9223E-03 | -2.9785E-02 | 2.7973E-03 | 3.4406E-03 | 1.2458E-03 | 5.479E-04 | -5.1227E-04 |
| 12 | -15.199 | -1.0889E-01 | 1.9848E-02 | 5.0867E-04 | -4.6399E-05 | -5.0323E-05 | -2.0974E-05 | 4.5453E-06 |
| 13 | -6.1904 | -4.1797E-02 | 8.6632E-03 | -1.4061E-03 | 9.3555E-05 | -1.5771E-06 | -2.5172E-07 | 1.2901E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.666 | mm | 0.0147 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.85 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
