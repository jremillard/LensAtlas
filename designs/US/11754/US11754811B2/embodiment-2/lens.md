# Miniature camera lens, 8 elements, 9.137 mm, f/2.2

- lens: US11754811B2/embodiment-2
- source: US11754811B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.137
- f_number: 2.2
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 9.137 mm at f/2.2, with a
half field of 23.2 degrees.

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
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop in the patent, stop |
| 2 | 3.228 | 0.955 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -922.222 | 0.223 | air | 2 in the patent, asphere |
| 4 | -22.551 | 0.255 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | -9.826 | 0.109 | air | 4 in the patent, asphere |
| 6 | 11.924 | 0.302 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 3.312 | 1.441 | air | 6 in the patent, asphere |
| 8 | 8.638 | 0.291 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 10.21 | 0.671 | air | 8 in the patent, asphere |
| 10 | 8.987 | 0.658 | 1.5346 / 55.7 | 9 in the patent, element 5, asphere |
| 11 | 27.145 | 1.089 | air | 10 in the patent, asphere |
| 12 | -61.959 | 0.684 | 1.5844 / 28.22 | 11 in the patent, element 6, asphere |
| 13 | -12.661 | 0.499 | air | 12 in the patent, asphere |
| 14 | 5.959 | 0.436 | 1.5346 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | 2.601 | 0.531 | air | 14 in the patent, asphere |
| 16 | -6.292 | 0.357 | 1.5346 / 55.7 | 15 in the patent, element 8, asphere |
| 17 | -10.339 | 0.62 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.235 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2204 | 7.3664E-04 | 1.7329E-05 | -1.4733E-06 | 2.7741E-06 | -1.041E-06 | 1.2302E-07 | -6.6076E-09 |
| 3 | 90 | 1.0301E-03 | 3E-04 | -2.0084E-04 | 5.3892E-05 | -8.4401E-06 | 7.7801E-07 | -4.1277E-08 |
| 4 | 89.99 | -3.4887E-03 | 2.369E-03 | -1.8462E-03 | 7.1816E-04 | -1.5023E-04 | 1.6622E-05 | -7.5238E-07 |
| 5 | -77.681 | -1.6574E-03 | -1.3194E-03 | -1.6808E-05 | 1.676E-04 | -4.4064E-05 | 2.6916E-06 | 4.0034E-07 |
| 6 | -22.985 | 7.8423E-04 | -6.8524E-04 | 1.1392E-03 | -4.1939E-04 | 1.0045E-04 | -1.8147E-05 | 1.6231E-06 |
| 7 | -2.9255 | -4.7049E-03 | 8.1474E-03 | -4.5444E-03 | 4.363E-03 | -3.3853E-03 | 1.7344E-03 | -5.3789E-04 |
| 8 | 5.9685 | -1.2716E-02 | 2.6632E-03 | -1.9203E-03 | 1.038E-03 | -2.7052E-04 | 3.8456E-05 | -2.4522E-06 |
| 9 | -11.34 | -1.4861E-02 | 5.1933E-03 | -5.2052E-03 | 4.1375E-03 | -2.1051E-03 | 7.0858E-04 | -1.4835E-04 |
| 10 | -1.5041 | -1.4122E-02 | 4.9795E-04 | 6.7798E-04 | -3.9103E-04 | 1.0082E-04 | -1.1395E-05 | 4.3392E-07 |
| 11 | -72.179 | -1.5278E-02 | -5.9437E-04 | 8.0518E-04 | -1.9676E-04 | -2.9238E-05 | 1.9161E-05 | -2.834E-06 |
| 12 | -89.749 | -6.3963E-03 | -9.8178E-03 | 4.0051E-03 | -1.4257E-03 | 4.0979E-04 | -8.9646E-05 | 1.126E-05 |
| 13 | 6.5289 | -1.698E-03 | -9.6131E-03 | 3.7437E-03 | -9.2822E-04 | 1.7014E-04 | -2.7237E-05 | 3.5845E-06 |
| 14 | -51.081 | -6.9651E-02 | 9.1108E-03 | -1.8231E-03 | 1.3384E-03 | -5.2517E-04 | 1.0612E-04 | -1.16E-05 |
| 15 | -10.591 | -4.8742E-02 | 7.386E-03 | 5.1117E-04 | -6.6748E-04 | 1.6027E-04 | -1.9557E-05 | 1.3514E-06 |
| 16 | 2.4383 | -3.159E-02 | 3.1059E-02 | -1.2128E-02 | 2.7152E-03 | -4.2033E-04 | 4.6367E-05 | -3.3544E-06 |
| 17 | 7.0305 | -2.9348E-02 | 2.4427E-02 | -8.2765E-03 | 1.6094E-03 | -2.0173E-04 | 1.6807E-05 | -9.0627E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.6844E-10 | -1.6601E-12 |
| 3 | 1.1634E-09 | -1.3465E-11 |
| 4 | 0 | 0 |
| 5 | -4.729E-08 | 0 |
| 6 | 0 | 0 |
| 7 | 9.0871E-05 | -6.3814E-06 |
| 8 | 0 | 0 |
| 9 | 1.737E-05 | -8.6943E-07 |
| 10 | 0 | 0 |
| 11 | 1.3408E-07 | 0 |
| 12 | -5.5853E-07 | 0 |
| 13 | -3.0296E-07 | 1.1601E-08 |
| 14 | 6.2692E-07 | -1.2406E-08 |
| 15 | -5.0291E-08 | 7.828E-10 |
| 16 | 1.3823E-07 | -2.4194E-09 |
| 17 | 2.8693E-08 | -4.0328E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.137 | mm | 0.0365 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 4 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
