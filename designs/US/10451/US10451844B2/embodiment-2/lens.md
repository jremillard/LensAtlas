# Miniature camera lens, 6 elements, 4.301 mm, f/2.2

- lens: US10451844B2/embodiment-2
- source: US10451844B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.301
- f_number: 2.2
- half_field_deg: 42.025
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.301 mm at f/2.2, with a half field of
42.025 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.2 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.025 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.883 | 0.668 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.857 | 0.056 | air | asphere |
| 3 | 6.136 | 0.243 | 1.902 / 25.1 | element 2, asphere |
| 4 | 3.572 | 0.312 | air | asphere |
| 5 | -32.846 | 0.493 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -3.744 | 0.335 | air | asphere |
| 7 | -5.635 | 0.16 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -6.99 | 0.358 | air | asphere |
| 9 | 2.977 | 0.43 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -43.637 | 0.79 | air | asphere |
| 11 | -1.323 | 0.2 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -8.3 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.15432 | 1.5244E-02 | -1.1387E-02 | -5.5614E-03 | 1.4746E-02 | -4.3749E-03 | 4.7676E-03 | -7.0559E-03 |
| 2 | 16.22 | -1.4675E-01 | 1.1277E-01 | -2.6633E-02 | -2.7661E-02 | 1.4471E-02 | 8.3258E-03 | -8.9315E-03 |
| 3 | 20.68 | -1.5764E-01 | 1.5996E-01 | -6.2303E-02 | -2.333E-02 | 1.0337E-02 | 1.1435E-02 | -5.0005E-03 |
| 4 | 5.0717 | -5.5631E-02 | 8.6672E-02 | -2.8937E-02 | 8.8437E-03 | -4.1567E-02 | 4.037E-02 | -1.0302E-02 |
| 5 | 0 | -5.9835E-02 | 2.3258E-03 | 2.9225E-03 | -9.818E-03 | 2.3912E-02 | -2.97E-02 | 1.4949E-02 |
| 6 | 1.6706 | -7.337E-02 | -1.1485E-02 | 4.2432E-03 | 1.6093E-03 | -1.4503E-02 | 9.0981E-03 | -1.535E-03 |
| 7 | -47.239 | -1.2439E-01 | 7.0279E-02 | -1.4153E-02 | -1.3191E-04 | 2.5026E-03 | -1.2808E-03 | 1.5336E-04 |
| 8 | -3.7032 | -1.217E-01 | 6.0951E-02 | -8.0399E-04 | -2.1075E-03 | -3.3381E-04 | 1.092E-04 | -3.9575E-07 |
| 9 | -0.9723 | -5.9848E-02 | -7.9148E-04 | -5.7678E-04 | -9.6111E-04 | 5.8316E-04 | -1.8931E-04 | 2.4784E-05 |
| 10 | -5821.8 | 3.2812E-02 | -3.1952E-02 | 9.0081E-03 | -1.5467E-03 | 1.7887E-04 | -1.5759E-05 | 8.7104E-07 |
| 11 | -1.6822 | 2.1973E-02 | -1.5697E-02 | 5.8206E-03 | -9.8915E-04 | 8.9945E-05 | -4.1752E-06 | 9.1514E-08 |
| 12 | -222.47 | 5.279E-03 | -8.3869E-03 | 2.6431E-03 | -5.1203E-04 | 5.2733E-05 | -2.656E-06 | 5.9027E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.301 | mm | 0.0172 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
