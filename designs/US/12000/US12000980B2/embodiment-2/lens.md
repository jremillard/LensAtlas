# Miniature camera lens, 6 elements, 2.916 mm, f/2.25

- lens: US12000980B2/embodiment-2
- source: US12000980B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.916
- f_number: 2.25
- half_field_deg: 43.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.916 mm at f/2.25, with a half
field of 43.77 degrees.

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
- Half field: 43.765 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.225 | air | stop in the patent, stop |
| 2 | 1 | 0.404 | 1.544 / 56.08 | 1 in the patent, element 1, asphere |
| 3 | 3.417 | 0.04 | air | 2 in the patent, asphere |
| 4 | 13.498 | 0.191 | 1.6913 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 4.009 | 0.152 | air | 4 in the patent, asphere |
| 6 | 24.205 | 0.222 | 1.6173 / 26.22 | 5 in the patent, element 3, asphere |
| 7 | -23.039 | 0.196 | air | 6 in the patent, asphere |
| 8 | 232.359 | 0.191 | 1.6497 / 21.45 | 7 in the patent, element 4, asphere |
| 9 | 8.34 | 0.37 | air | 8 in the patent, asphere |
| 10 | 2.913 | 0.455 | 1.544 / 56.06 | 9 in the patent, element 5, asphere |
| 11 | -4.545 | 0.351 | air | 10 in the patent, asphere |
| 12 | -1.549 | 0.268 | 1.5352 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 2.726 | 0.1 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.25 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1035 | 1.2206E-01 | 3.2901E-01 | -3.5282E+00 | 2.5424E+01 | -1.1445E+02 | 3.132E+02 | -5.1072E+02 |
| 3 | 4.5589 | -2.415E-01 | -1.0374E-01 | -9.7797E-01 | 1.9499E+01 | -1.1991E+02 | 3.8019E+02 | -6.3735E+02 |
| 4 | 245.77 | -1.4466E-01 | 3.2026E-01 | -1.0609E-01 | 1.1336E+01 | -8.1668E+01 | 2.7518E+02 | -4.5843E+02 |
| 5 | -48.96 | 1.6403E-01 | 1.333E+00 | -1.7322E+01 | 1.9884E+02 | -1.3629E+03 | 5.7351E+03 | -1.4474E+04 |
| 6 | 1494.7 | -2.6568E-01 | 1.545E+00 | -2.105E+01 | 1.7821E+02 | -1.0331E+03 | 3.8994E+03 | -9.1085E+03 |
| 7 | 672.58 | -3.1417E-01 | 8.2802E-01 | -1.7526E+00 | -3.1789E+01 | 2.9866E+02 | -1.304E+03 | 3.1729E+03 |
| 8 | 98548 | -7.8273E-01 | 1.5543E+00 | -1.7343E+00 | -2.4425E+01 | 1.7251E+02 | -5.9256E+02 | 1.1495E+03 |
| 9 | -733.87 | -6.0829E-01 | 1.3375E+00 | -3.6345E+00 | 8.3772E+00 | -1.4199E+01 | 1.6241E+01 | -1.1269E+01 |
| 10 | -27.814 | -1.8392E-01 | 2.0331E-01 | -6.7537E-01 | 1.4079E+00 | -1.862E+00 | 1.4195E+00 | -5.9693E-01 |
| 11 | 5.7181 | -2.0377E-01 | 1.911E-01 | -3.1927E-01 | 8.1337E-01 | -1.1423E+00 | 8.3597E-01 | -3.2963E-01 |
| 12 | -1.5932 | -8.9037E-01 | 1.6894E+00 | -1.5957E+00 | 9.2938E-01 | -3.4979E-01 | 8.5393E-02 | -1.3092E-02 |
| 13 | -68.192 | -4.2949E-01 | 6.9812E-01 | -6.3674E-01 | 3.6582E-01 | -1.3966E-01 | 3.5453E-02 | -5.7579E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.3778E+02 | -1.4816E+02 |
| 3 | 5.1539E+02 | -1.5725E+02 |
| 4 | 3.7642E+02 | -1.4447E+02 |
| 5 | 2.0152E+04 | -1.1793E+04 |
| 6 | 1.1799E+04 | -6.3087E+03 |
| 7 | -4.1575E+03 | 2.3111E+03 |
| 8 | -1.2113E+03 | 5.3519E+02 |
| 9 | 4.1607E+00 | -6.2014E-01 |
| 10 | 1.2913E-01 | -1.1248E-02 |
| 11 | 6.6843E-02 | -5.4827E-03 |
| 12 | 1.1486E-03 | -4.4108E-05 |
| 13 | 5.4031E-04 | -2.2172E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.916 | mm | 0.0117 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.765 deg | 2.92 | mm | 0.0584 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
