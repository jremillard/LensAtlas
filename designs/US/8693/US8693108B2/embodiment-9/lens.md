# Miniature camera lens, 5 elements, 3.08 mm, f/2.7

- lens: US8693108B2/embodiment-9
- source: US8693108B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 2.7
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.08 mm at f/2.7, with a half field
of 36.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.491 | 0.383 | 1.544 / 55.9 | element 1, asphere |
| 2 | -164.627 | 0.011 | air | asphere |
| 3 | infinity | 0.265 | air | stop |
| 4 | -1.346 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.655 | 0.126 | air | asphere |
| 6 | 2.409 | 0.385 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.681 | 0.442 | air | asphere |
| 8 | -0.97 | 0.484 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.638 | 0.11 | air | asphere |
| 10 | 2.897 | 0.355 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.705 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.481 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.5005 | 1.2701E-02 | 6.9309E-02 | -1.0526E+00 | 2.7912E+00 | -4.6359E+00 | 1.3257E+00 |
| 2 | -1 | -1.0674E-01 | -1.7677E-01 | -7.6101E-02 | -1.2303E+00 | 2.1962E+00 | -1.1185E+00 |
| 4 | -3.8983 | 1.0297E-01 | -2.1242E-01 | -2.5461E-01 | 2.1974E-01 | 7.3129E-01 | -7.7133E-01 |
| 5 | -50.857 | -3.1239E-02 | 4.6736E-01 | -9.6441E-01 | -1.7127E-01 | 1.801E+00 | -1.2314E+00 |
| 6 | -16.413 | -2.1799E-01 | 4.6252E-01 | -1.8645E+00 | 4.3707E+00 | -7.118E+00 | 4.2392E+00 |
| 7 | 0.83826 | -1.1984E-01 | -4.0818E-01 | 1.2268E+00 | -1.8234E+00 | 9.4352E-01 | 7.8441E-02 |
| 8 | -0.9801 | 4.9582E-03 | -3.9789E-01 | 5.1557E-01 | 9.5317E-01 | -1.4796E+00 | 5.2413E-01 |
| 9 | -3.248 | -3.6657E-01 | 5.5985E-01 | -9.6124E-01 | 1.3933E+00 | -9.0287E-01 | 2.0595E-01 |
| 10 | -83.516 | -1.3016E-01 | -3.3906E-02 | 9.2476E-02 | -8.5276E-02 | 3.1006E-02 | -3.5616E-03 |
| 11 | -6.3913 | -1.7438E-01 | 1.2674E-01 | -8.3401E-02 | 3.2474E-02 | -7.1783E-03 | 6.7411E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.46 | mm | 0.0277 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.85 | mm | 0.0148 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
