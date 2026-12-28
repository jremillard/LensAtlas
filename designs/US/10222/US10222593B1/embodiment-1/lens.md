# Miniature camera lens, 6 elements, 3.664 mm, f/2.2

- lens: US10222593B1/embodiment-1
- source: US10222593B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.664
- f_number: 2.2
- half_field_deg: 38.87
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.664 mm at f/2.2, with a half field of
38.87 degrees.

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
- Half field: 38.865 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.693 | 0.235 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.792 | 0.041 | air | 2 in the patent, asphere |
| 4 | 1.162 | 0.2 | 1.618 / 63.4 | 3 in the patent, element 2, asphere |
| 5 | 1.774 | 0.289 | air | 4 in the patent, asphere |
| 6 | 2.756 | 0.263 | 2.0018 / 19.32 | 5 in the patent, element 3, asphere |
| 7 | 1.898 | 0.101 | air | 6 in the patent, asphere |
| 8 | 7.558 | 0.846 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.932 | 0.912 | air | 8 in the patent, asphere |
| 10 | -1.975 | 0.389 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.026 | 0.119 | air | 10 in the patent, asphere |
| 12 | 3.743 | 0.558 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.864 | 0.501 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.8113 | -1.6141E-02 | 1.1335E-01 | -1.2115E-01 | 1.1746E-01 | 5.8489E-02 | -8.4384E-02 | 5.2483E-02 |
| 3 | -15.086 | -1.9117E-01 | 1.8652E-01 | 2.2019E-01 | -3.7208E-01 | 3.5629E-02 | 2.7624E-01 | 1.8721E-02 |
| 4 | 0.16676 | -3.4795E-01 | 1.5294E-01 | -2.6048E-01 | -1.7097E-01 | 1.4453E-01 | 2.4295E-01 | -1.6967E-01 |
| 5 | 0.77286 | 1.2846E-01 | -2.9591E-01 | -1.3501E-02 | 2.482E-02 | 5.7609E-02 | -3.166E-03 | -4.0889E-02 |
| 6 | 0.7616 | -2.2075E-01 | 9.5981E-02 | 2.9116E-03 | 7.3351E-04 | -2.9375E-02 | -2.4495E-02 | 1.4446E-02 |
| 7 | 0.083872 | -2.4476E-01 | 1.2576E-01 | -4.4781E-02 | -5.623E-03 | -3.8027E-03 | 2.5917E-03 | 1.762E-03 |
| 8 | -65.238 | 4.1863E-02 | -1.0061E-02 | -1.6924E-02 | 1.7513E-03 | 4.7972E-03 | 5.6206E-04 | -7.7672E-04 |
| 9 | -0.86471 | -5.9472E-03 | 5.1722E-04 | -3.946E-03 | 4.373E-05 | 6.654E-04 | 2.6151E-04 | -9.7679E-05 |
| 10 | -9.7668 | 2.4763E-02 | -3.5204E-03 | -2.7908E-03 | 4.3011E-04 | 2.9891E-05 | -1.5306E-04 | 6.763E-06 |
| 11 | -4.3535 | 2.0068E-02 | -5.6773E-03 | 4.7425E-03 | -5.0203E-04 | -1.1997E-04 | 1.3839E-06 | 2.2874E-07 |
| 12 | -10.797 | -1.2512E-01 | 1.9905E-02 | -8.6383E-04 | 1.2084E-04 | 8.7457E-05 | 1.2017E-05 | -9.8914E-06 |
| 13 | -4.7251 | -5.3392E-02 | 1.2906E-02 | -2.058E-03 | 1.0723E-04 | 1.3272E-05 | -2.1707E-06 | 7.2053E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.664 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.865 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
