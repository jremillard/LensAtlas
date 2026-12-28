# Miniature camera lens, 5 elements, 4.159 mm, f/2.2

- lens: US8934179B2/embodiment-2
- source: US8934179B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.159
- f_number: 2.2
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.159 mm at f/2.2, with a half field of 34.5 degrees.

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
- Half field: 34.499 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.225 | air | stop in the patent, stop |
| 2 | 1.874 | 0.584 | 1.535 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -21.965 | 0.1 | air | 2 in the patent, asphere |
| 4 | 33.438 | 0.26 | 1.635 / 23.91 | 3 in the patent, element 2, asphere |
| 5 | 2.343 | 0.238 | air | 4 in the patent, asphere |
| 6 | 3.866 | 0.61 | 1.535 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | 11.067 | 0.386 | air | 6 in the patent, asphere |
| 8 | 4.133 | 0.505 | 1.535 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 41.27 | 0.46 | air | 8 in the patent, asphere |
| 10 | 2.315 | 0.723 | 1.535 / 56.16 | 9 in the patent, element 5, asphere |
| 11 | 1.261 | 0.4 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.486 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.886 | 3.969E-02 | -2.319E-02 | 5.384E-02 | -4.879E-02 | 3.911E-03 | 5.711E-03 | -8.275E-04 |
| 3 | 438.8 | 1.085E-01 | -1.011E-01 | 2.255E-02 | -1.427E-02 | -2.987E-03 | 4.239E-03 | 6.893E-03 |
| 4 | 0.03059 | 3.059E-02 | 3.157E-02 | -1.821E-01 | 1.166E-01 | -1.491E-02 | 1.644E-03 | 2.378E-03 |
| 5 | -1.458 | -1.085E-01 | 2.07E-01 | -3.22E-01 | 2.36E-01 | -5.626E-02 | 2.691E-03 | 7.048E-05 |
| 6 | 0 | -1.362E-01 | 3.78E-02 | 4.319E-03 | -2.479E-02 | 6.121E-02 | -1.878E-02 | -3.516E-03 |
| 7 | 28.33 | -1.136E-01 | -2.293E-03 | -1.024E-03 | 2.075E-02 | 3.672E-03 | 0 | -8.156E-04 |
| 8 | -25.37 | 4.457E-02 | -4.656E-02 | -2.172E-02 | 1.441E-02 | 4.481E-03 | -2.487E-03 | 5.868E-05 |
| 9 | -76210 | -2.654E-02 | 8.015E-02 | -9.668E-02 | 4.17E-02 | -6.034E-03 | -1.193E-04 | 1.723E-05 |
| 10 | -14.32 | -1.977E-01 | 7.206E-02 | -1.899E-02 | 2.427E-03 | 0 | 0 | 0 |
| 11 | -4.589 | -1.031E-01 | 4.359E-02 | -1.337E-02 | 2.537E-03 | -2.484E-04 | 5.549E-06 | 5.752E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.159 | mm | 0.0166 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.244 | mm | 0.026 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.939 | mm | 0.0315 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.749 | mm | 0.086 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.515 | mm | 0.0681 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.788 | mm | 0.0543 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.499 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -3.98071): the printed radii, thickness and N=1.635
  give -3.981, not -3.939 (printed f2 fits N of about 1.642).
