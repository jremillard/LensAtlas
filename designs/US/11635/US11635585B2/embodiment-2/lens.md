# Miniature camera lens, 4 elements, 2.745 mm, f/2.2

- lens: US11635585B2/embodiment-2
- source: US11635585B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.745
- f_number: 2.2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.745 mm at f/2.2, with a half field
of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop in the patent, stop |
| 2 | 1.35 | 0.602 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 14.978 | 0.11 | air | 2 in the patent, asphere |
| 4 | 3.518 | 0.24 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 2.354 | 0.281 | air | 4 in the patent, asphere |
| 6 | -2.502 | 0.809 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.713 | 0.035 | air | 6 in the patent, asphere |
| 8 | 8.628 | 0.428 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 0.715 | 0.656 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.186 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.5568 | -6.5389E-02 | 4.4068E+00 | -5.8114E+01 | 4.4982E+02 | -2.1972E+03 | 6.8046E+03 | -1.298E+04 |
| 3 | 75.895 | -3.1134E-01 | -1.2886E+00 | 1.3011E+01 | -8.1693E+01 | 3.2218E+02 | -7.7764E+02 | 1.0769E+03 |
| 4 | -31.111 | -2.906E-01 | 3.5436E-01 | -8.5204E+00 | 7.1513E+01 | -3.1456E+02 | 8.4641E+02 | -1.3995E+03 |
| 5 | 5.2772 | -1.2928E-01 | 6.6491E-01 | -9.0156E+00 | 6.5773E+01 | -2.7696E+02 | 7.3947E+02 | -1.2368E+03 |
| 6 | 7.1568 | 3.8124E-01 | -5.3452E+00 | 5.3227E+01 | -3.3426E+02 | 1.3316E+03 | -3.3403E+03 | 5.121E+03 |
| 7 | -2.1256 | 3.7767E-01 | -2.1796E+00 | 6.9717E+00 | -1.4763E+01 | 2.0791E+01 | -1.8117E+01 | 9.1936E+00 |
| 8 | -96.922 | -4.6913E-01 | 5.0066E-01 | -4.7959E-01 | 5.7073E-01 | -4.9394E-01 | 2.5965E-01 | -8.0323E-02 |
| 9 | -5.8244 | -2.7393E-01 | 2.9433E-01 | -2.4088E-01 | 1.2822E-01 | -3.8919E-02 | 3.9037E-03 | 1.1928E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.3925E+04 | -6.4365E+03 |
| 3 | -7.3443E+02 | 1.5512E+02 |
| 4 | 1.319E+03 | -5.4651E+02 |
| 5 | 1.181E+03 | -4.8838E+02 |
| 6 | -4.3885E+03 | 1.612E+03 |
| 7 | -2.465E+00 | 2.6723E-01 |
| 8 | 1.3527E-02 | -9.5598E-04 |
| 9 | -3.9092E-04 | 3.3019E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.745 | mm | 0.011 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
