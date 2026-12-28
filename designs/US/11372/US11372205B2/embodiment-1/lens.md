# Miniature camera lens, 6 elements, 3.5 mm, f/1.8

- lens: US11372205B2/embodiment-1
- source: US11372205B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 1.8
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm at f/1.8, with a half field of
41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.268 | air | stop in the patent, stop |
| 2 | 1.981 | 0.351 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.619 | 0.131 | air | 2 in the patent, asphere |
| 4 | 1.873 | 0.354 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.722 | 0.139 | air | 4 in the patent, asphere |
| 6 | 3.881 | 0.553 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 10.1 | 0.137 | air | 6 in the patent, asphere |
| 8 | 3.704 | 0.261 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.564 | 0.182 | air | 8 in the patent, asphere |
| 10 | -14.616 | 0.615 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.316 | 0.915 | air | 10 in the patent, asphere |
| 12 | -25 | 0.358 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 2.021 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.151 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.8681 | -3.9537E-02 | 3.1144E-02 | -4.029E-02 | 2.2024E-02 | 0 | 0 | 0 |
| 3 | -8.3462 | -9.9746E-02 | 1.3823E-01 | -5.6366E-02 | 2.0363E-02 | 0 | 0 | 0 |
| 4 | 0.47998 | -2.4513E-01 | 1.2755E-01 | -1.6705E-01 | 2.7963E-01 | -2.3705E-01 | 4.5453E-02 | 0 |
| 5 | -1.2496 | -8.3899E-02 | -6.4699E-02 | 1.6055E-01 | -1.0305E-01 | 0 | 0 | 0 |
| 6 | -4.0025 | 9.8462E-03 | -2.5007E-02 | -6.0924E-02 | 7.4905E-02 | -3.8594E-02 | 0 | 0 |
| 7 | -9.8193 | -9.6902E-02 | 2.3212E-02 | -5.7594E-02 | -2.308E-02 | 4.765E-02 | -1.3472E-02 | 0 |
| 8 | -10 | -3.6537E-01 | 3.1922E-01 | -5.1889E-01 | 5.6427E-01 | -2.5471E-01 | 3.2638E-02 | 0 |
| 9 | -11.887 | -2.6567E-01 | 3.5816E-01 | -5.5133E-01 | 5.2335E-01 | -2.341E-01 | 3.7875E-02 | 0 |
| 10 | 25 | -6.3369E-02 | 1.3629E-01 | -1.8191E-01 | 1.1749E-01 | -2.8868E-02 | 0 | 0 |
| 11 | -5.2015 | -1.9265E-01 | 1.9219E-01 | -1.4819E-01 | 9.8887E-02 | -4.1303E-02 | 1.0358E-02 | -1.2853E-03 |
| 12 | 25 | -6.5827E-02 | 1.1223E-02 | 6.7074E-04 | -2.1735E-04 | 5.6737E-06 | 4.6438E-07 | 0 |
| 13 | -5.0649 | -5.9522E-02 | 2.0689E-02 | -6.2424E-03 | 1.3044E-03 | -1.7148E-04 | 1.2809E-05 | -4.1234E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
