# Miniature camera lens, 6 elements, 3.484 mm, f/2

- lens: US11209620B2/embodiment-3
- source: US11209620B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.484
- f_number: 2
- half_field_deg: 40.08
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.484 mm at f/2, with a half field of
40.08 degrees.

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
- Half field: 40.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.921 | 0.215 | 1.9591 / 17.47 | 1 in the patent, element 1, asphere |
| 3 | 1.592 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.761 | 0.475 | 1.788 / 47.37 | 3 in the patent, element 2, asphere |
| 5 | 5.785 | 0.211 | air | 4 in the patent, asphere |
| 6 | 3.732 | 0.22 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 3.672 | 0.23 | air | 6 in the patent, asphere |
| 8 | -7.615 | 0.462 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.242 | 0.231 | air | 8 in the patent, asphere |
| 10 | -0.871 | 0.405 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -1.435 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.528 | 1.055 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.584 | 0.816 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.33018 | -1.0713E-01 | -2.4952E-02 | -1.616E-02 | 1.3487E-02 | -4.9054E-02 | 5.726E-02 | -1.9779E-02 |
| 3 | -2.5943 | -1.6331E-01 | 1.8617E-01 | -1.2997E-01 | -2.7272E-01 | 1.4368E-01 | 3.3446E-01 | -2.4725E-01 |
| 4 | 1.3329 | -1.3909E-01 | 2.9005E-01 | -1.898E-01 | -1.695E-01 | 1.1399E-01 | 1.7601E-01 | -1.5274E-01 |
| 5 | -26.106 | -5.195E-02 | 5.1582E-02 | 5.1028E-02 | 3.0179E-02 | -1.0208E-01 | -1.7914E-01 | 1.6572E-01 |
| 6 | -11.374 | -2.2024E-01 | -2.5009E-02 | 4.9564E-03 | 6.2664E-02 | -1.6368E-03 | -1.6235E-01 | 1.7482E-01 |
| 7 | -20.037 | -1.043E-01 | -3.3834E-02 | 8.093E-02 | 1.1285E-01 | -6.326E-02 | -1.1142E-01 | 1.3339E-01 |
| 8 | 0 | -1.1461E-01 | 5.3786E-02 | 1.6561E-02 | 3.8723E-02 | 1.8876E-02 | -5.2869E-02 | -2.3367E-02 |
| 9 | 1.945 | -6.0469E-02 | 2.9024E-02 | 3.2646E-02 | 1.2742E-02 | 2.2088E-03 | -1.6502E-03 | -9.7912E-03 |
| 10 | -4.4057 | -7.6002E-02 | -4.5137E-03 | -2.1056E-03 | 2.297E-03 | 4.8995E-03 | -1.2608E-03 | -4.938E-04 |
| 11 | -3.1195 | 1.017E-02 | -2.258E-02 | 2.8357E-03 | 1.7295E-03 | 8.053E-04 | 3.0167E-04 | -2.2829E-04 |
| 12 | -10.006 | -8.9509E-02 | 1.5479E-02 | 1.0163E-05 | -1.2689E-04 | 1.1033E-07 | -4.1161E-06 | 7.5129E-07 |
| 13 | -5.4181 | -4.2838E-02 | 8.4757E-03 | -1.2722E-03 | 7.4917E-05 | -1.4777E-06 | 1.0909E-07 | -1.1613E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.484 | mm | 0.0139 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.08 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
