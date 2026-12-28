# Miniature camera lens, 6 elements, 4.438 mm, f/2.2

- lens: US10409035B2/embodiment-1
- source: US10409035B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.438
- f_number: 2.2
- half_field_deg: 41.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.438 mm at f/2.2, with a half field of
41.18 degrees.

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
- Half field: 41.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.908 | 0.472 | 1.713 / 53.87 | 1 in the patent, element 1, asphere |
| 3 | 6.476 | 0.047 | air | 2 in the patent, asphere |
| 4 | 6.694 | 0.263 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.158 | 0.396 | air | 4 in the patent, asphere |
| 6 | -17.634 | 0.679 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -5.229 | 0.299 | air | 6 in the patent, asphere |
| 8 | -4.276 | 0.325 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -11.056 | 0.362 | air | 8 in the patent, asphere |
| 10 | 3.379 | 0.536 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -10.189 | 0.83 | air | 10 in the patent, asphere |
| 12 | -1.441 | 0.286 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.799 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.141 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.39066 | 4.1718E-03 | -4.317E-03 | -1.6906E-02 | 1.7091E-03 | -9.7987E-03 | 4.1598E-03 | -7.1962E-03 |
| 3 | 15.487 | -1.282E-01 | 9.1751E-02 | -3.5604E-02 | -3.5067E-02 | 7.3201E-03 | 5.2374E-03 | -3.2451E-03 |
| 4 | 30.955 | -1.547E-01 | 1.8813E-01 | -5.5901E-02 | -2.6276E-02 | 6.0486E-03 | 9.8018E-03 | -4.1997E-03 |
| 5 | 5.4579 | -3.492E-02 | 7.2044E-02 | -2.662E-02 | 2.0619E-02 | -3.2301E-02 | 4.1918E-02 | -2.2469E-02 |
| 6 | 0 | -7.0605E-02 | -1.3936E-02 | -1.4184E-02 | -1.3235E-02 | 3.2439E-02 | -2.036E-02 | 1.7722E-02 |
| 7 | -23.642 | -6.9702E-02 | -1.7774E-02 | 9.2769E-03 | 6.0764E-03 | -1.2872E-02 | 9.5189E-03 | -1.1046E-03 |
| 8 | -36.346 | -1.2859E-01 | 7.1307E-02 | -1.3716E-02 | -2.4622E-04 | 2.4961E-03 | -1.2938E-03 | 1.1187E-04 |
| 9 | -22.324 | -1.2068E-01 | 5.9784E-02 | -1.2485E-03 | -2.1379E-03 | -3.2283E-04 | 1.1395E-04 | -1.2564E-06 |
| 10 | -2.6439 | -6.3694E-02 | 1.8483E-03 | 2.1401E-04 | -9.5535E-04 | 5.7692E-04 | -1.9453E-04 | 2.0749E-05 |
| 11 | 0 | 3.1278E-02 | -3.0791E-02 | 9.0634E-03 | -1.5763E-03 | 1.6913E-04 | -1.6986E-05 | 9.8596E-07 |
| 12 | -1.7111 | 2.2054E-02 | -1.5704E-02 | 5.8172E-03 | -9.9032E-04 | 8.964E-05 | -4.2319E-06 | 8.3894E-08 |
| 13 | -16.925 | 4.5323E-03 | -8.3365E-03 | 2.6494E-03 | -5.1183E-04 | 5.2722E-05 | -2.6553E-06 | 5.9635E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.438 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.18 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
