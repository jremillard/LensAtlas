# Miniature camera lens, 7 elements, 4.283 mm, f/1.59

- lens: US11249280B2/example-3
- source: US11249280B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.283
- f_number: 1.59
- half_field_deg: 39.91
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.283 mm at f/1.59, with a
half field of 39.91 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.097707 | 0.484782 | 1.546 / 56.114 | element 1, asphere |
| 2 | 3.212251 | 0.123479 | air | asphere |
| 3 | 2.895677 | 0.623098 | 1.546 / 56.114 | element 2, asphere |
| 4 | -16.0261 | 0.02 | air | asphere |
| 5 | 4.647233 | 0.2 | 1.679 / 19.236 | element 3, stop, asphere |
| 6 | 2.307581 | 0.603147 | air | asphere |
| 7 | -1200 | 0.298374 | 1.679 / 19.236 | element 4, asphere |
| 8 | -1200 | 0.210734 | air | asphere |
| 9 | 3.365553 | 0.307211 | 1.546 / 56.114 | element 5, asphere |
| 10 | 3.293292 | 0.236544 | air | asphere |
| 11 | 3.258679 | 0.377621 | 1.679 / 19.236 | element 6, asphere |
| 12 | 2.681749 | 0.140868 | air | asphere |
| 13 | 1.558894 | 0.541106 | 1.537 / 53.955 | element 7, asphere |
| 14 | 1.37 | 0.243037 | air | asphere |
| 15 | infinity | 0.11 | 1.5187 / 64.1664 |  |
| 16 | infinity | 0.669948 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.583 | 7.07E-02 | -8.15E-02 | 5.42E-02 | -4.79E-02 | 2.09E-02 | -1.1E-03 | -1.3E-03 |
| 2 | -20.327 | -5.2E-03 | -1.116E-01 | 6.03E-02 | 2.21E-02 | -3.13E-02 | 9.8E-03 | -2E-04 |
| 3 | -0.2671 | -3.65E-02 | -3.11E-02 | -1.59E-02 | 8E-02 | -1.64E-02 | -4E-02 | 2.65E-02 |
| 4 | 0 | 2.21E-02 | -9.6E-02 | 7.22E-02 | 9.09E-02 | -2.138E-01 | 1.659E-01 | -5.96E-02 |
| 5 | -4.5253 | -6.97E-02 | 4.32E-02 | -1.46E-01 | 4.306E-01 | -6.073E-01 | 4.481E-01 | -1.664E-01 |
| 6 | 0.5431 | -9.8E-02 | 1.133E-01 | -1.737E-01 | 2.753E-01 | -3.038E-01 | 2.109E-01 | -8.18E-02 |
| 7 | 0 | -1.94E-02 | -7.42E-02 | 1.045E-01 | -1.099E-01 | 1.045E-01 | -8.88E-02 | 4.59E-02 |
| 8 | 0 | -1.29E-02 | -9.75E-02 | 4.64E-02 | 4.72E-02 | -7.02E-02 | 3.3E-02 | -5.4E-03 |
| 9 | -43.017 | 1.335E-01 | -1.604E-01 | 7.03E-02 | -2.77E-02 | 1.68E-02 | -1E-02 | 3E-03 |
| 10 | -5.2037 | -2.85E-02 | 6.84E-02 | -1.295E-01 | 1.018E-01 | -4.63E-02 | 1.25E-02 | -1.8E-03 |
| 11 | -1.699 | 2.74E-02 | -1.873E-01 | 1.887E-01 | -1.26E-01 | 5.12E-02 | -1.18E-02 | 1.4E-03 |
| 12 | -0.0013 | -7.88E-02 | -3.14E-02 | 3.55E-02 | -2.06E-02 | 7.2E-03 | -1.4E-03 | 1E-04 |
| 13 | -0.8015 | -4.138E-01 | 1.98E-01 | -6.35E-02 | 1.57E-02 | -3E-03 | 4E-04 | -4E-05 |
| 14 | -1.2781 | -3E-01 | 1.664E-01 | -6.96E-02 | 2.1E-02 | -4.4E-03 | 6E-04 | -5E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2E-04 | 0 |
| 2 | -3E-04 | 0 |
| 3 | -5.1E-03 | 0 |
| 4 | 8.3E-03 | 0 |
| 5 | 2.47E-02 | 0 |
| 6 | 1.49E-02 | 0 |
| 7 | -9.8E-03 | 0 |
| 8 | 0 | 0 |
| 9 | -3E-04 | 0 |
| 10 | 1E-04 | 0 |
| 11 | -7E-05 | 0 |
| 12 | -6E-06 | 0 |
| 13 | 2E-06 | -5E-08 |
| 14 | 3E-06 | -5E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.283 | mm | 0.0171 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.589 | mm | 0.0767 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.541 | mm | 0.0363 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.987 | mm | 0.0559 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17555491.98 | mm | 140000 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 558.7 | mm | 4.47 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -30.322 | mm | 0.243 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1998.195 | mm | 16 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.91 deg | 3.69 | mm | 0.0738 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `f_element7` (calculated 25068.3): element 7 is nearly powerless and R14 is
  printed only as 1.37E+00, too coarse for 1998.195.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.5187 is the glass
  with 1.51680 at the d line.
