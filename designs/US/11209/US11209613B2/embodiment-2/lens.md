# Miniature camera lens, 6 elements, 3.225 mm, f/2.21

- lens: US11209613B2/embodiment-2
- source: US11209613B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.225
- f_number: 2.21
- half_field_deg: 44.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.225 mm at f/2.21, with a half field
of 44.84 degrees.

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
- Half field: 44.845 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.075 | air | stop in the patent, stop |
| 2 | 1.9 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.106 | 0.038 | air | 2 in the patent, asphere |
| 4 | 1.897 | 0.416 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 8.646 | 0.18 | air | 4 in the patent, asphere |
| 6 | -4.222 | 0.23 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -4.115 | 0.315 | air | 6 in the patent, asphere |
| 8 | -3.506 | 0.408 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.959 | 0.185 | air | 8 in the patent, asphere |
| 10 | -0.773 | 0.294 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.238 | 0.033 | air | 10 in the patent, asphere |
| 12 | 1.039 | 0.877 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.118 | 0.992 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.6301 | -3.9561E-02 | 2.0255E-01 | -1.9222E-01 | -1.1972E+00 | 2.2096E-01 | 8.8811E+00 | -1.1219E+01 |
| 3 | 4.7621 | 5.8948E-02 | 3.0749E-02 | -4.9479E-01 | -5.368E-04 | 2.0836E+00 | 5.0261E+00 | -1.5927E+01 |
| 4 | -0.68973 | 6.9262E-02 | 7.5116E-02 | -3.3383E-01 | -1.4697E-01 | 1.7192E+00 | 3.3947E+00 | -1.1044E+01 |
| 5 | -23.551 | -1.1008E-01 | -7.5129E-02 | -3.5004E-01 | 4.2891E-01 | 4.1909E-01 | -2.2965E+00 | 3.3382E+00 |
| 6 | 6.3367 | -1.4343E-01 | -1.0894E-01 | -1.1417E-01 | 3.1688E-03 | 1.8839E-01 | 9.0146E-01 | 1.0544E+00 |
| 7 | 3.8672 | -4.6256E-02 | -4.9161E-02 | 5.3494E-02 | 6.7148E-02 | -6.4337E-02 | -3.7558E-02 | 2.9912E-01 |
| 8 | -5.7503 | -1.1731E-01 | 3.0841E-02 | 1.5767E-02 | -2.4032E-02 | 1.2923E-04 | 9.1169E-02 | -7.3563E-02 |
| 9 | 1.3579 | -1.2439E-01 | 5.1329E-02 | 2.3943E-02 | 7.2354E-03 | 1.0095E-02 | 6.8324E-03 | 3.2666E-03 |
| 10 | -6.0335 | -4.1702E-02 | -1.0726E-02 | 4.7164E-03 | -7.9917E-04 | -4.9105E-03 | -2.3166E-03 | -3.1396E-04 |
| 11 | -5.3986 | 4.1979E-02 | -1.843E-02 | -1.3011E-03 | 3.3854E-04 | 1.9771E-04 | 6.2073E-05 | -2.4911E-05 |
| 12 | -7.2634 | -7.4173E-02 | 1.1169E-02 | 1.2672E-04 | -4.6291E-05 | -5.2181E-06 | -2.0398E-06 | 3.311E-07 |
| 13 | -4.6894 | -3.9475E-02 | 6.628E-03 | -9.4601E-04 | 5.4733E-05 | -3.7329E-07 | -7.2028E-08 | 5.4599E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.225 | mm | 0.0129 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.845 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
