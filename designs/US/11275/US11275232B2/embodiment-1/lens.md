# Wide-angle lens, 6 elements, 3.16 mm, f/2.2

- lens: US11275232B2/embodiment-1
- source: US11275232B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 2.2
- half_field_deg: 45.81
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens including
six lenses of ++-+-+ refractive powers". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.16 mm at f/2.2, with a half field of 45.81 degrees.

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
- Half field: 45.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.17 | air | stop in the patent, stop |
| 2 | -1.798 | 0.253 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | -1.572 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.904 | 0.561 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 4.68 | 0.183 | air | 4 in the patent, asphere |
| 6 | 11.107 | 0.293 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 8.263 | 0.269 | air | 6 in the patent, asphere |
| 8 | -5.935 | 0.373 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.985 | 0.365 | air | 8 in the patent, asphere |
| 10 | -0.677 | 0.276 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.087 | 0.041 | air | 10 in the patent, asphere |
| 12 | 0.969 | 0.705 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.068 | 0.942 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.2123 | -1.0841E-01 | 1.9288E-01 | -4.3181E-01 | 3.1429E-01 | 2.1472E+00 | -5.6609E+00 | 4.0924E+00 |
| 3 | -7.9637 | -2.3523E-01 | 4.5987E-01 | -6.8955E-01 | 2.0317E-01 | 1.9787E+00 | -3.7679E+00 | 2.1253E+00 |
| 4 | -2.9673 | 5.2796E-02 | 3.1167E-02 | -9.0518E-02 | 2.6703E-02 | 2.262E-02 | -5.4721E-02 | -3.1772E-02 |
| 5 | -60.521 | -8.2294E-02 | -1.4569E-01 | -1.7097E-02 | 1.4251E-01 | -7.6225E-02 | -3.8011E-02 | 2.5613E-02 |
| 6 | 114.76 | -1.5058E-01 | -1.4179E-01 | -8.7104E-02 | 1.8386E-01 | 1.5936E-01 | -4.2459E-02 | -7.5788E-02 |
| 7 | -12.699 | -5.614E-02 | -8.0806E-02 | 7.0877E-03 | 7.0092E-02 | 2.1491E-02 | -4.2754E-02 | 3.7977E-02 |
| 8 | 28.354 | -1.1176E-01 | 3.2241E-02 | 1.9152E-02 | -3.2007E-02 | -4.9004E-03 | 7.7743E-02 | -2.0354E-02 |
| 9 | 1.4373 | -9.7731E-02 | 6.1278E-02 | 2.5122E-02 | 1.0954E-02 | 1.4487E-02 | 5.7813E-03 | -3.2164E-03 |
| 10 | -4.8819 | 3.433E-03 | -3.9096E-03 | 6.1054E-03 | -3.0614E-03 | -4.2898E-03 | -1.0187E-03 | 6.5413E-04 |
| 11 | -5.8396 | 5.4696E-02 | -1.286E-02 | -1.394E-03 | 1.184E-05 | 1.6618E-04 | 3.0111E-05 | -6.8172E-06 |
| 12 | -5.7502 | -6.9612E-02 | 8.4969E-03 | 2.8394E-04 | -1.8293E-05 | -4.494E-06 | -2.1943E-06 | 2.7599E-07 |
| 13 | -4.3834 | -4.6612E-02 | 8.5862E-03 | -1.2177E-03 | 5.8984E-05 | 2.8734E-06 | -4.9541E-08 | -2.7393E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.81 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
