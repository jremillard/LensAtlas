# Miniature camera lens, 6 elements, 4.058 mm, f/2.19

- lens: US10914921B2/embodiment-1
- source: US10914921B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.058
- f_number: 2.19
- half_field_deg: 44.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.058 mm at f/2.19, with a half field
of 44.18 degrees.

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
- Half field: 44.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.004 | 0.433 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 6.718 | 0.038 | air | 2 in the patent, asphere |
| 4 | 3.235 | 0.219 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 2.847 | 0.321 | air | 4 in the patent, asphere |
| 6 | -4.297 | 0.21 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -14.403 | 0.105 | air | 6 in the patent, asphere |
| 8 | 6.244 | 0.467 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -17.796 | 0.734 | air | 8 in the patent, asphere |
| 10 | 11.582 | 0.762 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.665 | 0.619 | air | 10 in the patent, asphere |
| 12 | -2.062 | 0.393 | 1.7292 / 54.68 | 11 in the patent, element 6, asphere |
| 13 | 4.712 | 0.189 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.28609 | 4.6104E-03 | 5.5869E-03 | -1.4217E-02 | 1.6978E-02 | 1.1059E-03 | -9.6911E-03 | 7.0332E-03 |
| 3 | -141.94 | -1.7888E-02 | 4.0836E-03 | 1.7177E-02 | 1.1417E-02 | -8.0423E-04 | -9.0186E-03 | 9.2545E-03 |
| 4 | -19.306 | -4.113E-02 | -1.1471E-02 | 2.196E-02 | 1.922E-02 | 1.0885E-03 | -8.9476E-03 | -2.3533E-03 |
| 5 | -0.97074 | -5.4912E-02 | -3.2599E-02 | 2.2004E-03 | 1.0734E-02 | -7.0046E-03 | -7.2597E-03 | 6.8249E-03 |
| 6 | 13.505 | 2.6954E-03 | -5.6378E-03 | -1.1664E-02 | -3.7001E-03 | -5.4947E-03 | 4.1442E-03 | 1.6594E-02 |
| 7 | 111.7 | -4.0821E-02 | 5.5191E-02 | 1.4253E-02 | -1.6183E-02 | 6.1114E-03 | -3.5089E-03 | 2.447E-03 |
| 8 | -36.569 | -1.0827E-01 | 4.5358E-02 | 2.695E-03 | -1.07E-03 | -2.6481E-04 | -5.0506E-04 | -2.0572E-04 |
| 9 | 114.54 | -7.1829E-02 | 2.1997E-03 | -4.9744E-03 | 4.6401E-03 | 7.3097E-06 | -2.0833E-04 | 1.7619E-04 |
| 10 | -137.38 | -3.8672E-02 | 1.2369E-02 | -3.1925E-03 | -5.7664E-05 | 4.9085E-05 | 2.6245E-05 | -4.0954E-06 |
| 11 | -0.63547 | 2.9793E-02 | 5.7212E-03 | -6.0131E-04 | 2.4205E-04 | -3.5926E-05 | -6.2509E-06 | 1.1026E-06 |
| 12 | -3.7831 | -2.4609E-02 | 5.5022E-03 | 1.5972E-04 | -6.322E-05 | -6.0897E-06 | 1.5376E-06 | -7.5146E-08 |
| 13 | 0.82632 | -3.8121E-02 | 4.0403E-03 | -2.5769E-04 | 1.94E-05 | -6.3984E-06 | 8.1632E-07 | -3.2953E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.058 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
