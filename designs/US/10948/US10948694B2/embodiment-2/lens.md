# Miniature camera lens, 6 elements, 3.541 mm, f/2.2

- lens: US10948694B2/embodiment-2
- source: US10948694B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.541
- f_number: 2.2
- half_field_deg: 39.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.541 mm at f/2.2, with a half field of
39.77 degrees.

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
- Half field: 39.77 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.549 | 0.215 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.246 | 0.058 | air | 2 in the patent, asphere |
| 4 | 1.607 | 0.503 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 8.912 | 0.149 | air | 4 in the patent, asphere |
| 6 | 2.097 | 0.231 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 2.825 | 0.369 | air | 6 in the patent, asphere |
| 8 | -5.45 | 0.375 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.332 | 0.265 | air | 8 in the patent, asphere |
| 10 | -0.836 | 0.326 | 1.8081 / 22.76 | 9 in the patent, element 5, asphere |
| 11 | -1.201 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.56 | 1.039 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.388 | 0.831 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.61826 | -9.7728E-02 | 4.9522E-02 | -1.0755E-01 | -3.5408E-02 | 6.9372E-02 | 1.5128E-01 | -1.7268E-01 |
| 3 | -1.6944 | -1.0788E-01 | 2.2771E-01 | -2.3382E-01 | -3.3253E-01 | 3.1518E-01 | 5.3542E-01 | -5.5542E-01 |
| 4 | 1.2702 | -1.4875E-01 | 2.0108E-01 | -2.2007E-01 | -1.7518E-01 | 9.5541E-02 | 2.4308E-01 | -2.0139E-01 |
| 5 | -350 | -1.5387E-01 | 5.0569E-02 | -2.162E-02 | 5.4371E-02 | -8.1552E-02 | -1.3424E-01 | 1.829E-01 |
| 6 | -3.4151 | -1.9123E-01 | -5.4773E-03 | -6.0717E-02 | 1.3675E-01 | 3.2434E-02 | -2.509E-01 | 2.1649E-01 |
| 7 | -0.45966 | -8.327E-02 | -1.2162E-01 | 9.0525E-03 | 1.2863E-01 | -9.5696E-02 | -7.0009E-02 | 9.1631E-02 |
| 8 | 0 | -1.6311E-01 | 5.8655E-03 | -6.4037E-02 | -3.1243E-02 | 2.9583E-02 | 2.3414E-02 | -1.5111E-02 |
| 9 | 3.1603 | -1.2249E-01 | 2.4576E-02 | 1.7424E-02 | -1.8678E-02 | 1.0106E-02 | 1.2514E-02 | 5.0705E-03 |
| 10 | -4.266 | -7.9622E-02 | -1.18E-02 | -2.1066E-02 | 9.561E-03 | 7.9446E-03 | -7.9047E-03 | -1.5758E-03 |
| 11 | -3.6323 | -2.7457E-03 | -2.6557E-02 | 3.0327E-03 | 1.6843E-03 | 5.8419E-04 | 4.27E-04 | -2.4159E-05 |
| 12 | -10.327 | -1.1513E-01 | 1.9151E-02 | 3.6615E-04 | -3.667E-05 | -2.8658E-05 | -1.5757E-05 | 3.7603E-06 |
| 13 | -5.2773 | -4.7298E-02 | 9.9784E-03 | -1.601E-03 | 9.9249E-05 | -1.4409E-06 | -1.8526E-07 | 5.5746E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.541 | mm | 0.0142 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.77 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
