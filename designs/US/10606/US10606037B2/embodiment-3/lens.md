# Miniature camera lens, 6 elements, 4.142 mm, f/2.2

- lens: US10606037B2/embodiment-3
- source: US10606037B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.142
- f_number: 2.2
- half_field_deg: 43.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.142 mm at f/2.2, with a half field of
43.16 degrees.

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
- Half field: 43.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop in the patent, stop |
| 2 | 1.917 | 0.446 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.642 | 0.04 | air | 2 in the patent, asphere |
| 4 | 4.754 | 0.215 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.598 | 0.456 | air | 4 in the patent, asphere |
| 6 | -4.587 | 0.27 | 1.9229 / 18.9 | 5 in the patent, element 3, asphere |
| 7 | -10.661 | 0.113 | air | 6 in the patent, asphere |
| 8 | 7.195 | 0.411 | 1.755 / 52.32 | 7 in the patent, element 4, asphere |
| 9 | -44.945 | 0.69 | air | 8 in the patent, asphere |
| 10 | 13.667 | 0.642 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.221 | 0.816 | air | 10 in the patent, asphere |
| 12 | -1.602 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.656 | 0.141 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.072289 | 8.4949E-04 | -1.0532E-02 | -7.7189E-03 | -6.8493E-04 | -1.0457E-02 | 3.3219E-03 | -1.0069E-04 |
| 3 | 10.626 | -6.0891E-02 | 7.5898E-03 | 3.0621E-02 | -3.053E-02 | -2.9063E-03 | 7.8425E-03 | -2.3353E-03 |
| 4 | -22.322 | -2.2313E-02 | 3.7531E-02 | 2.3806E-02 | 1.0156E-02 | -4.9344E-03 | -2.5025E-03 | 1.1862E-03 |
| 5 | 0 | -3.0309E-03 | -1.6338E-02 | 1.3722E-01 | -1.9885E-01 | 1.4301E-01 | -1.6034E-02 | -1.1813E-02 |
| 6 | 15.552 | -3.0299E-02 | -9.0187E-03 | 2.167E-02 | -1.1393E-02 | -1.0548E-02 | 7.2025E-03 | 1.0325E-02 |
| 7 | 63.829 | -5.9745E-02 | 3.7247E-02 | 2.1194E-03 | -9.8454E-03 | 5.6745E-03 | -2.269E-03 | 1.5121E-03 |
| 8 | 9.2205 | -9.5059E-02 | 4.1756E-02 | -3.0935E-03 | -1.2926E-03 | 2.2975E-04 | 1.2967E-04 | -2.2734E-05 |
| 9 | 0 | -6.2564E-02 | 5.5707E-03 | -1.8126E-04 | 2.3083E-03 | -4.1455E-04 | 2.2119E-04 | -2.9813E-05 |
| 10 | -9.347 | -3.0631E-02 | 6.9792E-03 | -4.1115E-03 | 4.2348E-04 | 2.8713E-06 | 1.8869E-06 | 2.202E-07 |
| 11 | -0.35403 | 2.4916E-02 | 4.4454E-03 | -1.9272E-03 | 3.9431E-04 | -1.6073E-05 | -1.7649E-06 | -8.3763E-08 |
| 12 | -3.2201 | -4.0139E-02 | 7.4173E-03 | 1.2063E-04 | -5.5668E-05 | -5.2296E-06 | 1.1662E-06 | -6.0655E-08 |
| 13 | 3.4651 | -2.9177E-02 | 2.9042E-03 | -2.3131E-04 | 8.767E-06 | -4.5852E-06 | 7.5637E-07 | -3.9535E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.142 | mm | 0.0166 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.16 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
