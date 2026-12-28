# Miniature camera lens, 6 elements, 4.98 mm, f/3.2

- lens: US8385006B2/embodiment-9
- source: US8385006B2
- example: Embodiment 9, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.98
- f_number: 3.2
- half_field_deg: 32.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.98 mm at f/3.2, with a
half field of 32.8 degrees.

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
- Half field: 32.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.19443 | 0.753 | 1.544 / 55.9 | element 1, asphere |
| 2 | -7.6164 | 0.05 | air | asphere |
| 3 | infinity | 0.11 | air | stop |
| 4 | -26.0968 | 0.321 | 1.614 / 25.6 | element 2, asphere |
| 5 | 4.5566 | 0.651 | air | asphere |
| 6 | -2.86213 | 0.3 | 1.614 / 25.6 | element 3, asphere |
| 7 | -3.7081 | 0.278 | air | asphere |
| 8 | -3.5477 | 0.787 | 1.583 / 30.2 | element 4, asphere |
| 9 | -1.37413 | 0.05 | air | asphere |
| 10 | 2.17541 | 0.378 | 1.632 / 23.4 | element 5, asphere |
| 11 | 1.17976 | 0.846 | air | asphere |
| 12 | 36.1925 | 0.555 | 1.632 / 23.4 | element 6, asphere |
| 13 | 5.323 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.756384 | -5.26461E-03 | -2.20417E-02 | 1.24804E-02 | -2.21777E-02 | 0 | 0 |
| 2 | -45.8833 | -4.82011E-02 | -3.45321E-02 | 1.2858E-02 | -3.06938E-03 | -3.25773E-04 | 0 |
| 4 | -100 | 2.71727E-03 | -2.1717E-02 | 2.95137E-02 | 1.31657E-03 | -9.63819E-04 | 0 |
| 5 | -13.1337 | 4.98945E-02 | -3.34814E-03 | 4.92489E-03 | 1.00627E-02 | 4.14908E-04 | 0 |
| 6 | -6.82619 | -5.91562E-02 | -4.10717E-03 | 3.03064E-03 | -3.0348E-03 | 4.13012E-04 | 0 |
| 7 | 0.0964543 | -2.85195E-04 | 1.64971E-04 | 1.61449E-05 | -1.742E-04 | 0 | 0 |
| 8 | 0.0120215 | 1.79641E-04 | -7.43378E-04 | -4.5062E-04 | -1.84981E-05 | 0 | 0 |
| 9 | -2.24868 | -2.18579E-02 | -2.05121E-03 | -5.66288E-04 | 4.08493E-04 | 5.64212E-05 | 0 |
| 10 | -14.1219 | -4.91395E-02 | 3.65022E-03 | 4.63033E-04 | -6.10779E-05 | 5.74835E-06 | 0 |
| 11 | -4.73865 | -3.67593E-02 | 6.12007E-03 | -5.94934E-04 | 8.96944E-06 | 2.47353E-06 | 0 |
| 12 | -1 | -4.59986E-03 | 9.37229E-04 | -7.38096E-06 | -1.21675E-05 | 0 | 0 |
| 13 | 1.49423 | -3.19344E-02 | 2.51865E-03 | 7.15866E-05 | -2.06759E-05 | -4.87548E-07 | 5.96384E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.98 | mm | 0.0199 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.29 | mm | 0.0503 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.61 | mm | 0.189 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00025 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00025 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.94 | mm | 0.0795 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
