# Miniature camera lens, 6 elements, 4.182 mm, f/2.2

- lens: US10712536B2/embodiment-3
- source: US10712536B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.182
- f_number: 2.2
- half_field_deg: 42.81
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.182 mm at f/2.2, with a half field of
42.81 degrees.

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
- Half field: 42.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.01 | 0.463 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 27.924 | 0.02 | air | 2 in the patent, asphere |
| 4 | 5.173 | 0.24 | 1.8081 / 22.76 | 3 in the patent, element 2, asphere |
| 5 | 3.535 | 0.323 | air | 4 in the patent, asphere |
| 6 | -4.536 | 0.248 | 1.9591 / 17.47 | 5 in the patent, element 3, asphere |
| 7 | -9.966 | 0.116 | air | 6 in the patent, asphere |
| 8 | 6.907 | 0.519 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -17.47 | 0.674 | air | 8 in the patent, asphere |
| 10 | 20.481 | 0.662 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.085 | 0.895 | air | 10 in the patent, asphere |
| 12 | -1.477 | 0.182 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.691 | 0.152 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15558 | 9.2419E-03 | 1.1336E-02 | -1.5192E-02 | 1.4435E-02 | -4.4592E-03 | -3.4201E-04 | 2.4706E-03 |
| 3 | 171.99 | 8.8904E-03 | -9.7258E-03 | 2.0774E-02 | 6.1974E-03 | -1.5432E-03 | 1.5335E-03 | 3.1239E-03 |
| 4 | -17.544 | -2.1908E-02 | -8.2592E-03 | 1.6188E-02 | 1.445E-02 | 4.0467E-03 | 2.4843E-05 | -3.9403E-03 |
| 5 | -0.61976 | -6.0566E-02 | -1.0711E-02 | -3.754E-03 | 2.5694E-03 | 8.2556E-03 | 5.0754E-03 | -5.0197E-03 |
| 6 | 11.661 | -2.1487E-02 | 8.5956E-04 | -1.2598E-02 | 1.5356E-03 | -2.3709E-03 | -2.5081E-03 | 8.0574E-03 |
| 7 | 51.487 | -4.0542E-02 | 4.2048E-02 | 1.5775E-02 | -1.8219E-02 | 1.5156E-03 | -3.3839E-03 | 3.0583E-03 |
| 8 | -41.109 | -1.1114E-01 | 5.2629E-02 | -1.4059E-03 | -1.4647E-03 | -1.7809E-04 | -3.7064E-04 | 1.43E-04 |
| 9 | 50.363 | -7.2766E-02 | -4.1584E-03 | -2.199E-04 | 3.4893E-03 | -3.103E-04 | 1.4384E-04 | 3.2398E-04 |
| 10 | 49.566 | -2.6556E-02 | 3.1784E-03 | -3.6813E-03 | 3.3736E-04 | -2.2075E-05 | -6.2036E-06 | 4.4911E-06 |
| 11 | -0.33238 | 2.8878E-02 | 4.8255E-03 | -1.8073E-03 | 2.7956E-04 | -7.9425E-07 | -4.7216E-07 | -2.8077E-07 |
| 12 | -2.8942 | -4.0651E-02 | 8.0104E-03 | 1.6125E-04 | -6.6803E-05 | -7.0909E-06 | 1.1842E-06 | -2.9884E-08 |
| 13 | 3.5115 | -2.983E-02 | 3.2106E-03 | -2.9749E-04 | 6.4763E-06 | -4.0084E-06 | 7.7541E-07 | -4.1235E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.182 | mm | 0.0167 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.81 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
