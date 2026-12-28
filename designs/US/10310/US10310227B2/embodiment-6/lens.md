# Miniature camera lens, 7 elements, 4.17 mm, f/1.42

- lens: US10310227B2/embodiment-6
- source: US10310227B2
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 1.42
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.17 mm at f/1.42, with a half field of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop |
| 2 | 2.087 | 0.668 | 1.534 / 55.9 | element 1, asphere |
| 3 | 7.491 | 0.076 | air | asphere |
| 4 | 2.291 | 0.2 | 1.671 / 19.3 | element 2, asphere |
| 5 | 1.53 | 0.102 | air | asphere |
| 6 | 2.776 | 0.564 | 1.534 / 55.9 | element 3, asphere |
| 7 | 13.899 | 0.06 | air | asphere |
| 8 | infinity | 0.271 | air |  |
| 9 | 739.602 | 0.2 | 1.559 / 40.4 | element 4, asphere |
| 10 | 13.667 | 0.201 | air | asphere |
| 11 | 85.531 | 0.586 | 1.534 / 55.9 | element 5, asphere |
| 12 | -25.706 | 0.2 | air | asphere |
| 13 | 3.037 | 0.73 | 1.534 / 55.9 | element 6, asphere |
| 14 | 16.607 | 0.585 | air | asphere |
| 15 | -9.197 | 0.318 | 1.534 / 55.9 | element 7, asphere |
| 16 | 2.119 | 0.2 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.52123 | 6.7501E-03 | 3.8466E-03 | -6.3514E-03 | 6.4908E-03 | -3.4514E-03 | 9.5256E-04 | -8.7889E-05 |
| 3 | -5.5111 | -3.0211E-02 | 1.2727E-01 | -2.1244E-01 | 2.0248E-01 | -1.1131E-01 | 3.3287E-02 | -4.1665E-03 |
| 4 | -0.4 | -1.8195E-01 | 3.3178E-01 | -4.9878E-01 | 4.6362E-01 | -2.5469E-01 | 7.6548E-02 | -9.7702E-03 |
| 5 | -0.6 | -2.047E-01 | 3.3073E-01 | -4.2105E-01 | 2.9918E-01 | -9.8687E-02 | 7.149E-03 | 1.714E-03 |
| 6 | -5.5492 | -6.6854E-03 | 5.382E-02 | 4.1072E-02 | -1.9181E-01 | 2.1894E-01 | -1.0547E-01 | 1.8945E-02 |
| 7 | -57.411 | -2.4778E-02 | 7.0201E-04 | 1.5467E-02 | -1.9584E-02 | 1.0199E-02 | -1.4796E-03 | -2.14E-04 |
| 9 | -6.0793 | -1.7342E-01 | 1.7991E-02 | -4.3519E-02 | 1.3125E-01 | -1.3975E-01 | 7.3883E-02 | -1.5389E-02 |
| 10 | -0.000071763 | -1.4188E-01 | -3.0183E-02 | 4.4309E-02 | 3.2749E-03 | -6.3614E-03 | -1.3962E-03 | 1.3427E-03 |
| 11 | -46.232 | -2.1015E-02 | -2.9224E-02 | -1.1476E-02 | -5.0416E-02 | 1.8155E-01 | -2.3872E-01 | 1.6046E-01 |
| 12 | -10.807 | -1.378E-01 | 1.3369E-01 | -1.9136E-01 | 1.885E-01 | -1.3292E-01 | 6.4713E-02 | -2.161E-02 |
| 13 | -36.614 | 1.3398E-02 | -1.4464E-01 | 2.0567E-01 | -2.4699E-01 | 2.0499E-01 | -1.1107E-01 | 3.7223E-02 |
| 14 | -5.511 | -1.1324E-02 | -4.1586E-03 | -3.2995E-02 | 2.5862E-02 | -9.8116E-03 | 1.4895E-03 | 1.4898E-04 |
| 15 | -89.979 | -3.0902E-01 | 3.3468E-01 | -3.1558E-01 | 1.9497E-01 | -8.2045E-02 | 2.3861E-02 | -4.4893E-03 |
| 16 | -19.379 | -1.0372E-01 | 9.2664E-02 | -6.1913E-02 | 2.5352E-02 | -6.4034E-03 | 1.0147E-03 | -9.9114E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 4.7351E-04 | 0 |
| 11 | -5.6255E-02 | 8.0341E-03 |
| 12 | 4.5813E-03 | -4.8235E-04 |
| 13 | -7.0397E-03 | 5.7791E-04 |
| 14 | -6.8028E-05 | 5.1332E-06 |
| 15 | 4.8117E-04 | -2.2093E-05 |
| 16 | 5.4834E-06 | -1.3182E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.19 | mm | 0.0415 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.67 | mm | 0.0614 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.38 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -24.92 | mm | 0.199 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 37.09 | mm | 0.297 | printed | TABLE-US-00020 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.83 | mm | 0.0546 | printed | TABLE-US-00020 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
