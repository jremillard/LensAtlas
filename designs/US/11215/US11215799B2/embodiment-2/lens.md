# Miniature camera lens, 6 elements, 3.844 mm, f/2.03

- lens: US11215799B2/embodiment-2
- source: US11215799B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.844
- f_number: 2.03
- half_field_deg: 39.98
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.844 mm at f/2.03, with a half field
of 39.98 degrees.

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
- Half field: 39.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 1.792 | 0.24 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 2.041 | 0.09 | air | 2 in the patent, asphere |
| 4 | 2.857 | 0.617 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4.599 | 0.062 | air | 4 in the patent, asphere |
| 6 | 3.875 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.894 | 0.536 | air | 6 in the patent, asphere |
| 8 | 16.785 | 0.322 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 6.728 | 0.338 | air | 8 in the patent, asphere |
| 10 | 7.849 | 0.646 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.221 | 0.252 | air | 10 in the patent, asphere |
| 12 | -2.697 | 0.52 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.627 | 0.739 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7366 | -9.0745E-03 | -4.4272E-02 | -7.4458E-03 | -1.7895E-02 | -1.4228E-02 | 2.7182E-02 | -4.9722E-03 |
| 3 | -1.8135 | -1.6547E-02 | -3.3146E-02 | -3.958E-02 | -4.678E-03 | 1.5597E-02 | 1.0242E-02 | -4.3566E-03 |
| 4 | -0.2431 | 4.4275E-03 | 7.2836E-03 | -7.2347E-03 | 4.0523E-03 | 7.0169E-03 | 2.5269E-03 | -5.0542E-03 |
| 5 | -62.39 | -4.8118E-02 | -1.0525E-03 | 2.0623E-02 | -6.8855E-04 | -1.74E-03 | -3.6579E-03 | -5.5376E-04 |
| 6 | 0 | -6.0451E-02 | -4.9066E-03 | 5.4148E-03 | 1.3701E-03 | 2.3269E-03 | 3.881E-03 | -4.8043E-03 |
| 7 | -7.3274 | 3.2857E-02 | -3.5772E-03 | -1.27E-02 | 1.2168E-02 | 1.0273E-02 | -1.1015E-02 | 3.9027E-03 |
| 8 | 0 | -1.4115E-01 | 5.0859E-02 | 6.3652E-03 | -1.9418E-02 | -1.6228E-04 | 9.301E-03 | -4.475E-03 |
| 9 | 0 | -1.8835E-01 | 6.3117E-02 | -1.4994E-02 | -2.7015E-04 | 1.8448E-03 | 3.7633E-04 | -3.1405E-04 |
| 10 | 0 | -8.0273E-02 | 2.239E-04 | 3.6758E-03 | 1.3569E-04 | 8.1715E-07 | 2.197E-05 | -1.4487E-05 |
| 11 | -3.9925 | -2.9245E-02 | 1.6292E-02 | -2.9953E-04 | -2.4861E-04 | -4.0228E-05 | -1.1097E-06 | 1.3592E-06 |
| 12 | 0 | 9.3183E-03 | 3.9399E-03 | 1.6136E-04 | -2.5283E-05 | -7.3271E-06 | -8.8864E-07 | 2.5256E-07 |
| 13 | -10.279 | -2.7357E-02 | 4.4634E-03 | -5.5966E-04 | 1.9915E-05 | 1.3591E-06 | -1.5205E-07 | 6.2546E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.844 | mm | 0.0154 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.98 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
