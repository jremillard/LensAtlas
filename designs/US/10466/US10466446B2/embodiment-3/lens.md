# Miniature camera lens, 6 elements, 4.151 mm, f/2.2

- lens: US10466446B2/embodiment-3
- source: US10466446B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.151
- f_number: 2.2
- half_field_deg: 43.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.151 mm at f/2.2, with a half field of
43.01 degrees.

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
- Half field: 43.005 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 1.993 | 0.467 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.311 | 0.04 | air | 2 in the patent, asphere |
| 4 | 5.334 | 0.215 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 4.198 | 0.432 | air | 4 in the patent, asphere |
| 6 | -4.065 | 0.21 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -14.306 | 0.081 | air | 6 in the patent, asphere |
| 8 | 5.923 | 0.375 | 1.7738 / 47.17 | 7 in the patent, element 4, asphere |
| 9 | 67.347 | 0.745 | air | 8 in the patent, asphere |
| 10 | 12.437 | 0.671 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.313 | 0.871 | air | 10 in the patent, asphere |
| 12 | -1.769 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.78 | 0.133 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.5007E-03 | -7.4386E-03 | 1.6979E-04 | -4.1857E-03 | -1.522E-02 | 5.2374E-03 | 0 |
| 3 | 0 | -4.727E-02 | -4.1885E-03 | 1.0337E-02 | -1.6808E-02 | -5.7291E-03 | -1.7464E-04 | 6.3916E-03 |
| 4 | -28.39 | -2.7018E-02 | 7.2456E-03 | 2.109E-02 | 1.2214E-02 | -2.6788E-03 | -3.1999E-03 | 1.8672E-03 |
| 5 | 0 | -2.1097E-02 | 6.3431E-03 | 1.7298E-02 | 4.8833E-03 | 8.9063E-03 | 5.943E-03 | -4.5413E-03 |
| 6 | 10.955 | -8.8616E-03 | -1.0323E-02 | -3.1899E-03 | 8.3294E-03 | 6.0358E-03 | 4.7918E-03 | 4.0101E-03 |
| 7 | 125.14 | -4.6871E-02 | 3.8734E-02 | 5.4849E-03 | -9.6882E-03 | 6.8643E-03 | -3.5631E-03 | 1.4961E-03 |
| 8 | 0 | -9.9306E-02 | 4.4401E-02 | -1.9112E-03 | -1.1286E-03 | 7.5362E-05 | 5.1911E-05 | 2.4244E-05 |
| 9 | 0 | -6.7765E-02 | 8.6781E-03 | -9.6521E-04 | 3.1346E-03 | -3.1014E-04 | 1.982E-04 | -2.1373E-05 |
| 10 | 24.914 | -2.6512E-02 | 5.9467E-03 | -3.2881E-03 | 2.6038E-04 | -2.6597E-07 | 2.6519E-06 | 7.7979E-07 |
| 11 | -0.32482 | 2.0998E-02 | 5.0829E-03 | -1.7666E-03 | 2.661E-04 | -5.4342E-06 | -9.9833E-07 | -1.0683E-07 |
| 12 | -2.9967 | -4.1653E-02 | 7.732E-03 | 1.1328E-04 | -6.3583E-05 | -5.7956E-06 | 1.2832E-06 | -5.2429E-08 |
| 13 | 3.6329 | -3.1659E-02 | 3.1372E-03 | -2.1817E-04 | 5.915E-06 | -4.8362E-06 | 8.1738E-07 | -4.1615E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.151 | mm | 0.0166 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.005 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
