# Miniature camera lens, 6 elements, 4.323 mm, f/2.2

- lens: US10353170B2/embodiment-1
- source: US10353170B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.323
- f_number: 2.2
- half_field_deg: 42.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.323 mm at f/2.2, with a half field of
42.16 degrees.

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
- Half field: 42.155 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.949 | 0.457 | 1.713 / 53.87 | 1 in the patent, element 1, asphere |
| 3 | 6.71 | 0.049 | air | 2 in the patent, asphere |
| 4 | 6.602 | 0.266 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.13 | 0.393 | air | 4 in the patent, asphere |
| 6 | -12.282 | 0.682 | 1.713 / 53.87 | 5 in the patent, element 3, asphere |
| 7 | -4.51 | 0.342 | air | 6 in the patent, asphere |
| 8 | -3.952 | 0.3 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -12.14 | 0.378 | air | 8 in the patent, asphere |
| 10 | 3.159 | 0.549 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -12.439 | 0.821 | air | 10 in the patent, asphere |
| 12 | -1.463 | 0.258 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -9.497 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.50491 | 1.8285E-03 | -6.4913E-03 | -1.9175E-02 | 2.9318E-04 | -9.4304E-03 | 5.7013E-03 | -6.9525E-03 |
| 3 | 13.95 | -1.2968E-01 | 9.0245E-02 | -3.3914E-02 | -3.3101E-02 | 7.3818E-03 | 3.9237E-03 | -2.9148E-03 |
| 4 | 30.807 | -1.514E-01 | 1.9021E-01 | -5.6399E-02 | -2.6808E-02 | 7.0596E-03 | 1.0402E-02 | -6.6029E-03 |
| 5 | 5.4925 | -3.1949E-02 | 7.1443E-02 | -2.9055E-02 | 1.793E-02 | -3.3517E-02 | 4.3049E-02 | -1.8766E-02 |
| 6 | 0 | -5.7397E-02 | -1.2553E-02 | -1.2834E-02 | -1.0983E-02 | 3.4461E-02 | -1.9467E-02 | 1.7201E-02 |
| 7 | -24.03 | -6.6996E-02 | -1.5441E-02 | 1.0186E-02 | 6.0504E-03 | -1.3139E-02 | 9.3432E-03 | -1.1285E-03 |
| 8 | -38.977 | -1.2933E-01 | 7.1889E-02 | -1.3392E-02 | -1.2624E-04 | 2.5446E-03 | -1.2748E-03 | 1.1224E-04 |
| 9 | -84.169 | -1.1948E-01 | 5.9831E-02 | -1.2735E-03 | -2.1464E-03 | -3.2458E-04 | 1.1417E-04 | -8.9445E-07 |
| 10 | -3.4071 | -6.5264E-02 | 2.9536E-03 | 1.5585E-04 | -9.7735E-04 | 5.8822E-04 | -1.9184E-04 | 2.0501E-05 |
| 11 | 0 | 2.3873E-02 | -2.9346E-02 | 9.078E-03 | -1.5879E-03 | 1.6702E-04 | -1.6913E-05 | 1.1235E-06 |
| 12 | -1.7253 | 2.2075E-02 | -1.5708E-02 | 5.8165E-03 | -9.9039E-04 | 8.9638E-05 | -4.2311E-06 | 8.4171E-08 |
| 13 | -13.143 | 4.5548E-03 | -8.3203E-03 | 2.651E-03 | -5.117E-04 | 5.2733E-05 | -2.6542E-06 | 5.9778E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.323 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.155 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
