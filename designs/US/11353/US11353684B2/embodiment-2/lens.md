# Miniature camera lens, 6 elements, 3.803 mm, f/2.1

- lens: US11353684B2/embodiment-2
- source: US11353684B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.803
- f_number: 2.1
- half_field_deg: 38.13
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.803 mm at f/2.1, with a half field of
38.13 degrees.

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
- Half field: 38.13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop in the patent, stop |
| 2 | 2.7623 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.7384 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.6089 | 0.672 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -11.843 | 0.366 | air | 4 in the patent, asphere |
| 6 | 2.7105 | 0.229 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.4396 | 0.575 | air | 6 in the patent, asphere |
| 8 | -2.4344 | 0.68 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.3805 | 0.03 | air | 8 in the patent, asphere |
| 10 | 7.1982 | 0.604 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -5.7864 | 0.43 | air | 10 in the patent, asphere |
| 12 | -1.774 | 0.265 | 1.816 / 46.62 | 11 in the patent, element 6, asphere |
| 13 | 6.1108 | 0.102 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -19.655 | -3.453E-02 | 1.3568E-02 | -1.5749E-01 | 7.7478E-02 | 2.9037E-01 | -4.3862E-01 | 1.8406E-01 |
| 3 | -18.785 | 5.8762E-04 | 2.398E-02 | -2.5835E-01 | 4.1975E-01 | -3.2296E-01 | 8.5695E-02 | 1.277E-02 |
| 4 | -14.887 | 1.1226E-01 | 5.6157E-02 | -1.4444E-01 | 1.4894E-01 | -6.6728E-02 | -1.6609E-03 | 8.1766E-03 |
| 5 | 23.635 | -7.293E-02 | 6.2546E-02 | 6.3136E-02 | -1.9185E-01 | 3.0402E-01 | -2.5251E-01 | 7.6887E-02 |
| 6 | 3.9704 | -2.6329E-01 | -1.0223E-02 | 5.0423E-02 | -1.1935E-02 | -1.0964E-02 | 7.8042E-03 | -1.4738E-02 |
| 7 | -3.3554 | -1.522E-01 | -1.5466E-02 | 4.6049E-02 | 8.152E-03 | -9.5198E-03 | -1.2323E-02 | 7.7402E-03 |
| 8 | 2.65 | 2.3538E-02 | -3.9761E-02 | -4.0487E-03 | -1.961E-02 | -1.8564E-03 | 1.0267E-02 | 3.9338E-03 |
| 9 | -2.5904 | -9.2304E-02 | 1.2504E-02 | -1.1838E-02 | -1.2292E-03 | -1.2118E-03 | 4.5944E-05 | 9.4304E-04 |
| 10 | 16.177 | -6.8142E-02 | -2.3199E-03 | -1.3419E-03 | 1.7026E-04 | 3.9101E-04 | 3.7361E-05 | -5.92E-05 |
| 11 | 8.567 | -1.292E-02 | -1.7151E-02 | 1.6157E-03 | 4.1002E-04 | -3.5864E-05 | -1.5799E-05 | 1.8363E-05 |
| 12 | -5.2821 | -5.5391E-02 | 1.8995E-03 | 5.0627E-04 | -2.5397E-04 | -1.7861E-05 | 5.6041E-06 | 6.9935E-06 |
| 13 | 4.5671 | -5.3073E-02 | 1.0469E-02 | -1.6594E-03 | 4.3103E-05 | 9.4227E-06 | 3.8864E-07 | -1.625E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.803 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.13 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
