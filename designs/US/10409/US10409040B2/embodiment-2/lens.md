# Miniature camera lens, 6 elements, 3.799 mm, f/2.1

- lens: US10409040B2/embodiment-2
- source: US10409040B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.799
- f_number: 2.1
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.799 mm at f/2.1, with a half field of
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
- Half field: 38.225 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 2.785 | 0.24 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.742 | 0.048 | air | 2 in the patent, asphere |
| 4 | 1.699 | 0.564 | 1.5891 / 61.25 | 3 in the patent, element 2, asphere |
| 5 | -12.112 | 0.636 | air | 4 in the patent, asphere |
| 6 | 28.475 | 0.23 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 4.773 | 0.385 | air | 6 in the patent, asphere |
| 8 | -2.501 | 0.396 | 1.8014 / 45.45 | 7 in the patent, element 4, asphere |
| 9 | -1.505 | 0.035 | air | 8 in the patent, asphere |
| 10 | 5.518 | 0.553 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | 5.506 | 0.633 | air | 10 in the patent, asphere |
| 12 | -7.439 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 2.7 | 0.197 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.79 | -2.8011E-02 | -5.0947E-02 | -1.5976E-02 | 5.9971E-02 | 8.9523E-03 | -8.1304E-02 | 4.6243E-02 |
| 3 | -9.9535 | -7.7485E-02 | 1.9176E-02 | -3.2872E-02 | 5.6497E-02 | -6.803E-02 | 3.8661E-02 | -3.3948E-03 |
| 4 | -6.8925 | 3.0968E-02 | 6.0266E-02 | -2.9913E-02 | 1.2754E-03 | -7.4376E-03 | 1.3337E-02 | -4.6172E-03 |
| 5 | 0 | -2.0311E-02 | 2.8288E-02 | -7.9247E-04 | -2.2397E-03 | 5.2069E-03 | -2.3537E-02 | 1.2677E-02 |
| 6 | 0 | -2.7995E-01 | 3.8729E-02 | 5.7718E-02 | -6.2941E-02 | 1.8407E-04 | 4.5035E-02 | -2.1557E-02 |
| 7 | 0 | -2.4124E-01 | 7.5119E-02 | -1.1618E-02 | 5.976E-03 | 3.1369E-04 | -1.7482E-03 | 1.8864E-03 |
| 8 | 2.0843 | 5.6299E-02 | -6.5466E-03 | 1.9221E-02 | 1.2983E-03 | -3.0522E-03 | -4.5484E-04 | 5.5778E-04 |
| 9 | -3.2869 | -4.8046E-02 | 2.9931E-02 | 9.7134E-03 | -2.7398E-03 | -3.9445E-04 | 1.8684E-04 | -1.3826E-04 |
| 10 | 0 | -2.3746E-02 | 2.9509E-03 | -4.7974E-03 | 5.2465E-04 | 1.5225E-04 | -7.0656E-07 | -1.5703E-05 |
| 11 | 0 | -2.6912E-02 | 5.6093E-03 | -8.3789E-04 | 9.7116E-05 | 6.4311E-06 | -6.3301E-06 | 3.0719E-07 |
| 12 | 6.8119 | -7.1604E-02 | 1.8894E-02 | 1.0523E-03 | -3.2459E-04 | -3.4895E-05 | -1.6986E-06 | 1.1001E-06 |
| 13 | -14.262 | -4.9752E-02 | 9.7815E-03 | -8.6134E-04 | -4.6309E-05 | 3.0196E-06 | 1.0221E-06 | -3.636E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.799 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.225 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
