# Miniature camera lens, 6 elements, 4.461 mm, f/2.2

- lens: US10156705B1/embodiment-3
- source: US10156705B1
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.461
- f_number: 2.2
- half_field_deg: 41.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.461 mm at f/2.2, with a half field of
41.16 degrees.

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
- Half field: 41.165 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.725 | 0.594 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 10.977 | 0.051 | air | 2 in the patent, asphere |
| 4 | 5.904 | 0.292 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 2.765 | 0.481 | air | 4 in the patent, asphere |
| 6 | -1334.586 | 0.467 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -6.47 | 0.219 | air | 6 in the patent, asphere |
| 8 | -3.644 | 0.402 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -9.438 | 0.323 | air | 8 in the patent, asphere |
| 10 | 3.218 | 0.463 | 1.741 / 52.64 | 9 in the patent, element 5, asphere |
| 11 | 50.522 | 0.959 | air | 10 in the patent, asphere |
| 12 | -1.392 | 0.25 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -7.26 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.32717 | 4.6227E-03 | 2.3189E-03 | -2.1252E-02 | 2.8783E-03 | -1.3957E-03 | 9.6873E-03 | -1.2479E-02 |
| 3 | 49.372 | -1.2286E-01 | 1.1409E-01 | -3.7273E-02 | -4.2459E-02 | 4.4878E-03 | 8.5079E-03 | -2.5541E-03 |
| 4 | 23.17 | -1.3858E-01 | 1.8512E-01 | -6.601E-02 | -3.3184E-02 | 3.387E-03 | 1.1098E-02 | -8.4398E-04 |
| 5 | 4.7382 | -4.4395E-02 | 8.9586E-02 | -4.5643E-02 | 8.8829E-03 | -2.1604E-02 | 5.566E-02 | -3.5108E-02 |
| 6 | 0 | -7.221E-02 | -1.5562E-02 | -1.2928E-02 | -2.202E-02 | 3.0119E-02 | -1.7598E-02 | 1.243E-02 |
| 7 | -40.62 | -7.221E-02 | -2.8962E-02 | 5.4641E-03 | 6.2296E-03 | -1.2958E-02 | 7.9728E-03 | -6.6271E-04 |
| 8 | -34.283 | -1.1381E-01 | 7.6962E-02 | -1.4954E-02 | -5.5566E-04 | 2.1335E-03 | -1.3197E-03 | 1.924E-04 |
| 9 | -15.863 | -1.1728E-01 | 5.8438E-02 | -1.1391E-03 | -2.0909E-03 | -3.1307E-04 | 1.1294E-04 | -9.3213E-07 |
| 10 | -1.3585 | -5.9128E-02 | 6.4146E-04 | -2.5818E-04 | -8.8585E-04 | 6.0361E-04 | -1.922E-04 | 2.2448E-05 |
| 11 | 0 | 2.4027E-02 | -3.015E-02 | 8.9774E-03 | -1.6174E-03 | 1.7676E-04 | -1.443E-05 | 7.8741E-07 |
| 12 | -1.5745 | 2.365E-02 | -1.5553E-02 | 5.821E-03 | -9.9126E-04 | 8.9471E-05 | -4.238E-06 | 8.5557E-08 |
| 13 | -311.68 | 3.5101E-03 | -8.2841E-03 | 2.6947E-03 | -5.1309E-04 | 5.2813E-05 | -2.6896E-06 | 6.0229E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.461 | mm | 0.0178 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.165 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
