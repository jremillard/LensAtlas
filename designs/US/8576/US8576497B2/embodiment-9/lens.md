# Miniature camera lens, 5 elements, 5.02 mm, f/2.6

- lens: US8576497B2/embodiment-9
- source: US8576497B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.02
- f_number: 2.6
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 5.02 mm at f/2.6, with a
half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.0185 | 0.6 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.67683 | 2.361 | air | asphere |
| 3 | 5.4491 | 1.95 | 1.544 / 55.9 | element 2, asphere |
| 4 | -14.9662 | -0.06 | air | asphere |
| 5 | infinity | 0.12 | air | stop |
| 6 | 3.8475 | 1.169 | 1.544 / 55.9 | element 3, asphere |
| 7 | -55.186 | 0.572 | air | asphere |
| 8 | 12.4821 | 0.36 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.9278 | 0.2 | air | asphere |
| 10 | 3.4676 | 0.531 | 1.544 / 55.9 | element 5, asphere |
| 11 | 66.6667 | 3 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 2.607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.929133 | 1.17727E-03 | -1.10551E-03 | 1.1058E-04 | -4.42622E-06 | 0 | 0 |
| 2 | -0.911122 | 2.16624E-02 | 1.92189E-03 | -4.75319E-04 | 1.26223E-04 | 0 | 0 |
| 3 | 0 | 4.82158E-03 | 3.53084E-04 | -9.00336E-05 | 2.81596E-05 | 0 | 0 |
| 4 | -50.2582 | -1.39527E-03 | 1.34832E-03 | -2.20979E-04 | 6.23662E-05 | 0 | 0 |
| 6 | -0.208482 | -1.83611E-03 | 7.2753E-04 | -1.60037E-04 | 0 | 0 | 0 |
| 7 | 745 | -1.56E-02 | -3.35E-04 | 2.56E-04 | 0 | 0 | 0 |
| 8 | 5.18339 | -4.33061E-02 | 5.94513E-03 | -7.67586E-04 | 1.93065E-04 | -1.09174E-05 | -1.35234E-06 |
| 9 | -5.54796 | -1.50658E-02 | 1.35097E-03 | 9.33714E-04 | -9.96052E-05 | 0 | 0 |
| 10 | -1 | 6.9627E-03 | -2.25148E-04 | 1.27976E-04 | -7.83222E-05 | 0 | 0 |
| 11 | -55.0508 | 2.3738E-02 | 5.2527E-03 | -1.73532E-03 | 8.52158E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.02 | mm | 0.0201 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.49 | mm | 0.0359 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.6 | mm | 0.0608 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.66 | mm | 0.0533 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.98 | mm | 0.0478 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.7 | mm | 0.0536 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
