# Miniature camera lens, 6 elements, 3.326 mm, f/2.08

- lens: US11428898B2/embodiment-1
- source: US11428898B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.326
- f_number: 2.08
- half_field_deg: 44.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.326 mm at f/2.08, with a half field
of 44.48 degrees.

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
- Half field: 44.475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 2.143 | 0.413 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 95.932 | 0.167 | air | 2 in the patent, asphere |
| 4 | -24.796 | 0.426 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 595.873 | 0.065 | air | 4 in the patent, asphere |
| 6 | 10.43 | 0.212 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 7.554 | 0.268 | air | 6 in the patent, asphere |
| 8 | -3.697 | 0.409 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.899 | 0.162 | air | 8 in the patent, asphere |
| 10 | -0.781 | 0.285 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.134 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.113 | 0.927 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.137 | 1.05 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.9225 | -6.1704E-02 | -4.8182E-02 | 9.1973E-02 | -2.6037E-01 | -3.095E-01 | 1.2695E+00 | -9.8642E-01 |
| 3 | -120.06 | -6.4375E-02 | 5.9342E-03 | -1.5558E-01 | 1.4364E-01 | -1.4995E-01 | 2.2948E-01 | -2.5664E-01 |
| 4 | 106.17 | 6.0778E-03 | -4.065E-02 | 1.8208E-01 | -2.2963E-01 | -9.675E-01 | 2.3889E+00 | -1.671E+00 |
| 5 | -35.617 | -5.5984E-02 | -6.1482E-02 | -1.645E-02 | 1.6056E-01 | -3.1925E-01 | 3.8532E-02 | 8.366E-02 |
| 6 | 52.798 | -1.6546E-01 | -1.2108E-01 | -4.7645E-02 | 1.8177E-01 | 7.7841E-02 | -1.7382E-01 | 8.1059E-02 |
| 7 | -1.3677 | -5.5668E-02 | -8.9587E-02 | -9.0263E-03 | 5.618E-02 | 2.9349E-02 | -4.8812E-02 | 3.767E-02 |
| 8 | -11.872 | -1.0362E-01 | 3.7606E-02 | -8.2882E-04 | -5.8073E-02 | -3.7961E-02 | 7.8682E-02 | -1.1063E-02 |
| 9 | 1.3401 | -1.0401E-01 | 6.1553E-02 | 1.9218E-02 | 1.2953E-03 | 7.7245E-03 | 5.4033E-03 | -1.1248E-03 |
| 10 | -5.4217 | -9.9011E-03 | -3.0761E-03 | 1.048E-02 | -1.0022E-03 | -5.4055E-03 | -2.4675E-03 | 1.1008E-03 |
| 11 | -4.0271 | 4.7635E-02 | -1.5839E-02 | -2.0539E-03 | 1.6592E-04 | 1.7871E-04 | 3.866E-05 | -1.8036E-06 |
| 12 | -7.5666 | -6.669E-02 | 1.0263E-02 | 1.3017E-04 | -4.5123E-05 | -6.727E-06 | -2.405E-06 | 3.8862E-07 |
| 13 | -4.5159 | -3.6805E-02 | 6.9909E-03 | -9.644E-04 | 5.6903E-05 | -1.4259E-07 | -4.7197E-08 | -7.7591E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.326 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.475 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
