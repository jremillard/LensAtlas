# Telephoto lens, 14 elements, 145.66 mm, f/8.25

- lens: US12601898B2/example-7
- source: US12601898B2
- example: Example 7, TABLE-US-00020 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 145.66
- f_number: 8.25
- half_field_deg: 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 14 elements and one aspheric surface. The focal length is 145.66 mm at f/8.25, with a half field
of 10.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.7942 | 1.5004 | 1.91082 / 35.25 | element 1 |
| 2 | 108.7645 | 0.0997 | air |  |
| 3 | 24.2556 | 2.9593 | 1.497 / 81.54 | element 2 |
| 4 | 783.5374 | 1.3941 | air |  |
| 5 | -79.0677 | 1.5001 | 1.64 / 60.21 | element 3 |
| 6 | 383.3119 | 0.65 | 1.59833 / 20.31 | element 4 |
| 7 | 490.4342 | 1.8522 | air | asphere |
| 8 | 42.0909 | 1.6651 | 1.90366 / 31.32 | element 5 |
| 9 | 17.183 | 3.1591 | 1.497 / 81.54 | element 6 |
| 10 | -101.4058 | 2.8157 | air |  |
| 11 | infinity | 2.0738 | air | stop |
| 12 | 31.0121 | 2.7441 | 1.74693 / 51.01 | element 7 |
| 13 | 15.0369 | 2.5103 | 1.56732 / 42.81 | element 8 |
| 14 | 24.106 | 8.7158 | air |  |
| 15 | -78.5559 | 1.8375 | 1.85025 / 30.05 | element 9 |
| 16 | -10.7712 | 1.5099 | 1.816 / 46.55 | element 10 |
| 17 | 22.9573 | 1.9919 | air |  |
| 18 | 24.2583 | 4.1493 | 1.60342 / 38.01 | element 11 |
| 19 | -13.2263 | 1.5005 | 1.788 / 47.52 | element 12 |
| 20 | 47.0185 | 5.9424 | air |  |
| 21 | 47.2146 | 6.3316 | 1.62004 / 36.26 | element 13 |
| 22 | -29.7474 | 3.6742 | air |  |
| 23 | -25.8573 | 1.3996 | 1.94595 / 17.98 | element 14 |
| 24 | -54.7644 | 32.0661 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -2.1272702E-06 | -3.1648017E-08 | 1.0381418E-09 | -8.9155235E-12 | -3.401735E-13 | 8.9702198E-15 | -7.6335774E-17 |

| surface | A18 | A20 |
|---|---|---|
| 7 | 2.6597878E-19 | -8.1110642E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 145.66 | mm | 0.583 | printed | TABLE-US-00020 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.3 deg | 27.35 | mm | 0.547 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
