# Miniature camera lens, 6 elements, 3.785 mm, f/2.1

- lens: US10288847B1/embodiment-1
- source: US10288847B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.785
- f_number: 2.1
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.785 mm at f/2.1, with a half field of
38.23 degrees.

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
- Half field: 38.235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 2.3082 | 0.23 | 1.7225 / 29.23 | 1 in the patent, element 1, asphere |
| 3 | 1.7189 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.8506 | 0.54 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -8.2196 | 0.684 | air | 4 in the patent, asphere |
| 6 | -5.7085 | 0.313 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 125.5667 | 0.212 | air | 6 in the patent, asphere |
| 8 | -2.5372 | 0.669 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.722 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.3724 | 0.598 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -9.5927 | 0.729 | air | 10 in the patent, asphere |
| 12 | -1.9901 | 0.23 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.2835 | 0.141 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.8576 | -5.9269E-02 | -3.1631E-02 | 2.0074E-02 | -1.1129E-01 | 2.3073E-01 | -2.2163E-01 | 8.2067E-02 |
| 3 | -3.2738 | -2.1613E-02 | 6.4955E-03 | -2.3133E-01 | 3.8992E-01 | -3.6623E-01 | 1.6449E-01 | -2.2873E-02 |
| 4 | -5.312 | 1.0864E-01 | 1.52E-02 | -1.1855E-01 | 1.7805E-01 | -6.8567E-02 | -1.6167E-02 | 9.868E-03 |
| 5 | -63.194 | -3.4057E-02 | 1.6882E-03 | 1.2363E-01 | -1.907E-01 | 3.1889E-01 | -2.4761E-01 | 5.7949E-02 |
| 6 | 27.812 | -1.8396E-01 | -1.1542E-03 | 8.0828E-02 | -3.4957E-02 | -1.9694E-02 | 3.6266E-02 | -2.3171E-02 |
| 7 | -72.143 | -1.4007E-01 | 1.2474E-02 | 1.9226E-02 | 3.0785E-03 | 4.5635E-04 | -5.1448E-03 | 1.3026E-03 |
| 8 | 2.6744 | 8.6698E-02 | -6.1543E-02 | 1.4519E-02 | 8.6636E-03 | -1.2785E-03 | -2.877E-03 | 1.8669E-03 |
| 9 | -3.7688 | -8.1249E-02 | 2.0946E-02 | -5.4172E-03 | -2.0584E-03 | -5.3608E-04 | 9.6625E-05 | 2.2263E-04 |
| 10 | 2.1281 | -4.4276E-02 | 3.3929E-03 | -2.6664E-03 | -6.835E-04 | 1.2293E-04 | 5.4855E-05 | -1.1458E-05 |
| 11 | 21.638 | 1.0208E-02 | -9.8242E-03 | 2.3907E-04 | 2.1096E-04 | 3.1446E-05 | 4.3104E-06 | 1.1489E-06 |
| 12 | -1.0607 | -4.5323E-02 | 9.0626E-03 | 1.3609E-03 | -4.2904E-05 | -2.1219E-05 | -2.7337E-06 | 4.0223E-07 |
| 13 | -5.9966 | -5.197E-02 | 1.352E-02 | -1.6023E-03 | 5.768E-06 | 9.0369E-06 | 5.9301E-07 | -1.1742E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.785 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.235 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
