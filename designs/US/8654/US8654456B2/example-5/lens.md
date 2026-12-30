# Telephoto lens with a diffractive surface, 390.1 mm, f/2.9

- lens: US8654456B2/example-5
- source: US8654456B2
- example: Numerical Example 5, in text.md
- type: camera lens, telephoto
- elements: 14
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.1
- f_number: 2.9
- half_field_deg: 3.17
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Canon. A diffractive surface between two elements takes away part of the color
error, so the lens can be short and light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.425 | 24.63 | 1.48749 / 70.2 | element 1, asphere |
| 2 | -1508.501 | 5.5 | 1.60342 / 38.0 | diffractive, element 2 |
| 3 | -21178.745 | 78.9 | air |  |
| 4 | 104.704 | 17.75 | 1.49700 / 81.5 | element 3, asphere |
| 5 | -139.477 | 3 | 1.61340 / 44.3 | element 4 |
| 6 | 141.171 | 16.41 | air |  |
| 7 | 413.1 | 3.27 | 1.80809 / 22.8 | element 5 |
| 8 | 19398.784 | 3.2 | 1.88300 / 40.8 | element 6 |
| 9 | 151.131 | 87.8 | air | asphere |
| 10 | infinity | 4.02 | air | stop |
| 11 | 120.225 | 2.18 | 1.84666 / 23.8 | element 7 |
| 12 | 50.399 | 8.53 | 1.65160 / 58.5 | element 8 |
| 13 | -196.061 | 9.51 | air |  |
| 14 | 122.401 | 5.28 | 1.84666 / 23.8 | element 9 |
| 15 | -83.172 | 1.9 | 1.72000 / 50.2 | element 10 |
| 16 | 51.793 | 3.21 | air |  |
| 17 | -219.982 | 1.67 | 1.88300 / 40.8 | element 11 |
| 18 | 62.616 | 4.63 | air |  |
| 19 | 104.534 | 3.62 | 1.74950 / 35.3 | element 12 |
| 20 | -1418.268 | 6.2 | air |  |
| 21 | 63.857 | 6.95 | 1.77250 / 49.6 | element 13, asphere |
| 22 | -265.964 | 1.87 | 1.54814 / 45.8 | element 14 |
| 23 | 128.501 | 3 | air |  |
| 24 | infinity | 2.2 | 1.48749 / 70.2 | filter |
| 25 | infinity | 63.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.169585 | -7.15187E-09 | -2.82795E-13 | -1.85228E-16 | 4.30052E-21 | 2.82371E-24 | -3.72223E-28 |
| 4 | 0.00260765 | -9.39197E-08 | -2.13547E-11 | 2.17446E-16 | 4.89125E-18 | -3.55012E-21 | 7.10652E-25 |
| 9 | 2.16633 | -4.85657E-08 | -1.20783E-11 | -3.04459E-15 | 3.29034E-17 | -3.80144E-20 | 1.32879E-23 |
| 21 | -0.665834 | 2.08542E-07 | 6.71257E-10 | -5.56397E-12 | 2.13048E-14 | -3.73667E-17 | 2.46283E-20 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -1.5148E-05 | 2.92997E-10 | -2.41768E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.1 | mm | 1.56 | printed | lens table of Numerical Example 5 |
| bf | paraxial image distance from the last surface |  | 63.77 | mm | 0.255 | printed | Numerical Example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
