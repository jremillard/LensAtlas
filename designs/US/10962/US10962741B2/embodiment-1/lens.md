# Miniature camera lens, 6 elements, 3.671 mm, f/2.2

- lens: US10962741B2/embodiment-1
- source: US10962741B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.671
- f_number: 2.2
- half_field_deg: 38.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.671 mm at f/2.2, with a half field of
38.95 degrees.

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
- Half field: 38.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.804 | 0.215 | 1.8929 / 20.36 | 1 in the patent, element 1, asphere |
| 3 | 1.338 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.423 | 0.52 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 7.061 | 0.117 | air | 4 in the patent, asphere |
| 6 | 1.875 | 0.228 | 1.64 / 60.08 | 5 in the patent, element 3, asphere |
| 7 | 2.343 | 0.379 | air | 6 in the patent, asphere |
| 8 | -4.591 | 0.363 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.348 | 0.395 | air | 8 in the patent, asphere |
| 10 | -0.868 | 0.245 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -1.103 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.819 | 1.031 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.325 | 0.825 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.80387 | -1.1156E-01 | 6.4089E-02 | -6.3424E-02 | -2.3795E-02 | 3.6066E-02 | 1.0742E-01 | -1.0716E-01 |
| 3 | -2.7848 | -1.4213E-01 | 1.9007E-01 | -6.0765E-02 | -3.0568E-01 | 1.8906E-01 | 5.8541E-01 | -5.3708E-01 |
| 4 | 0.95802 | -2.5411E-01 | 2.5782E-01 | -2.3733E-01 | -1.4076E-01 | 1.7118E-01 | 1.9564E-01 | -2.2914E-01 |
| 5 | -350 | -1.0985E-01 | 3.426E-03 | 2.2395E-02 | -2.4184E-03 | -7.5755E-02 | -9.1805E-02 | 2.01E-01 |
| 6 | -3.4147 | -1.845E-01 | 2.7022E-02 | -6.6609E-02 | 1.8043E-02 | 1.1289E-04 | -6.2821E-02 | 1.3545E-01 |
| 7 | -0.40438 | -8.4382E-02 | -1.0723E-01 | 3.6521E-02 | 7.529E-02 | -7.8189E-02 | -1.2063E-01 | 1.2147E-01 |
| 8 | 0 | -1.717E-01 | 3.8476E-02 | -5.1792E-02 | -1.2649E-02 | 4.6747E-02 | 5.8678E-02 | -1.0978E-01 |
| 9 | 3.3072 | -1.418E-01 | 3.5357E-02 | 3.3781E-02 | -1.0856E-02 | 6.0547E-03 | 9.5826E-03 | 1.6603E-02 |
| 10 | -4.9989 | -8.8514E-02 | -1.0818E-02 | -1.5015E-02 | 9.0871E-03 | 2.7573E-03 | -2.801E-03 | -1.0603E-03 |
| 11 | -4.2962 | -3.6851E-03 | -3.0386E-02 | 2.7878E-03 | 2.8755E-03 | 1.2339E-03 | 4.4768E-04 | -3.4364E-04 |
| 12 | -15.969 | -1.0757E-01 | 1.8795E-02 | 2.9647E-04 | -5.4781E-05 | -3.3017E-05 | -1.6551E-05 | 3.7743E-06 |
| 13 | -6.3148 | -4.1645E-02 | 8.5577E-03 | -1.3762E-03 | 8.0527E-05 | -8.0395E-07 | -7.2162E-08 | -1.0033E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.671 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.95 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
