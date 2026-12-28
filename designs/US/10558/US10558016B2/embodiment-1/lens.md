# Miniature camera lens, 6 elements, 3.732 mm, f/2.2

- lens: US10558016B2/embodiment-1
- source: US10558016B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.732
- f_number: 2.2
- half_field_deg: 38.44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.732 mm at f/2.2, with a half field of
38.44 degrees.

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
- Half field: 38.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 3.115 | 0.235 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.997 | 0.07 | air | 2 in the patent, asphere |
| 4 | 1.149 | 0.2 | 1.5533 / 71.68 | 3 in the patent, element 2, asphere |
| 5 | 1.679 | 0.217 | air | 4 in the patent, asphere |
| 6 | 2.365 | 0.332 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.537 | 0.103 | air | 6 in the patent, asphere |
| 8 | 4.637 | 0.846 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.051 | 0.691 | air | 8 in the patent, asphere |
| 10 | -3.877 | 0.253 | 1.8513 / 40.1 | 9 in the patent, element 5, asphere |
| 11 | -3.126 | 0.603 | air | 10 in the patent, asphere |
| 12 | 2.296 | 0.513 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.137 | 0.43 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.84382 | -3.0025E-02 | 1.8076E-01 | -1.6721E-01 | 6.1808E-02 | 1.1221E-01 | 1.2847E-02 | -2.8484E-02 |
| 3 | -22.833 | -1.4384E-01 | 1.5849E-01 | 2.1978E-01 | -3.0878E-01 | 2.0048E-03 | 1.6512E-01 | 2.3321E-01 |
| 4 | -0.0013691 | -3.9742E-01 | 1.6998E-01 | -2.3192E-01 | -1.9013E-01 | 1.3265E-01 | 2.6767E-01 | -1.3912E-01 |
| 5 | 0.18014 | 5.5607E-02 | -2.4278E-01 | 2.5448E-03 | 2.3127E-02 | 2.199E-02 | -4.5173E-02 | -2.2376E-02 |
| 6 | 0.6774 | -2.3724E-01 | 1.5012E-01 | -5.1273E-03 | -1.3258E-02 | -3.3968E-02 | -2.8255E-02 | 3.6001E-03 |
| 7 | 0.027767 | -2.4028E-01 | 1.1175E-01 | -4.4345E-02 | -5.6191E-03 | -5.5162E-03 | 1.117E-03 | 1.7233E-03 |
| 8 | -0.64431 | 4.9483E-02 | -8.8882E-03 | -1.9901E-02 | 3.0795E-05 | 4.7555E-03 | 9.4995E-04 | -7.5955E-04 |
| 9 | -0.74955 | -1.0249E-02 | 5.0975E-03 | -3.541E-03 | 1.3885E-03 | 1.3465E-03 | 3.659E-04 | -7.1995E-05 |
| 10 | -26.77 | -1.4757E-02 | 3.2462E-03 | 1.0202E-03 | -4.969E-04 | -3.3268E-04 | -4.314E-05 | 8.0875E-05 |
| 11 | -0.30645 | 2.9364E-02 | -3.911E-03 | 3.9067E-03 | -4.0668E-04 | 1.883E-07 | 2.6599E-05 | -3.8584E-06 |
| 12 | -15.763 | -1.3466E-01 | 2.5306E-02 | -5.4782E-04 | -1.6023E-04 | -8.9602E-06 | 9.9841E-06 | -1.5261E-06 |
| 13 | -4.4733 | -6.2277E-02 | 1.3332E-02 | -1.4351E-03 | -4.3467E-05 | 1.6246E-05 | 5.5821E-08 | -1.0479E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.732 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.44 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
