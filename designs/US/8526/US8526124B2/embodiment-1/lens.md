# Telephoto lens with a diffractive surface, 585 mm, f/4.12

- lens: US8526124B2/embodiment-1
- source: US8526124B2
- example: Numerical Embodiment 1, in text.md
- type: camera lens, telephoto
- elements: 14
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 585
- f_number: 4.12
- half_field_deg: 2.118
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.118 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 456.265 | 16.36 | 1.48749 / 70.2 | element 1, asphere |
| 2 | -306.433 | 148.39 | air |  |
| 3 | 150.795 | 4.2 | 1.72047 / 34.7 | element 2 |
| 4 | 86.085 | 19.17 | 1.43875 / 94.9 | diffractive, element 3 |
| 5 | -198.729 | 19.41 | air |  |
| 6 | 844.357 | 6.56 | 1.80809 / 22.8 | element 4 |
| 7 | -119.505 | 4 | 1.80000 / 29.8 | element 5 |
| 8 | 112.974 | 56.47 | air |  |
| 9 | infinity | 24.58 | air | stop |
| 10 | 62.33 | 1.9 | 1.83481 / 42.7 | element 6 |
| 11 | 28.464 | 8.57 | 1.48749 / 70.2 | element 7 |
| 12 | 180.259 | 2 | air |  |
| 13 | 476.171 | 2.81 | 1.84666 / 23.9 | element 8 |
| 14 | -203.497 | 1.7 | 1.77250 / 49.6 | element 9 |
| 15 | 80.921 | 2.8 | air |  |
| 16 | -172.136 | 2.5 | 1.77250 / 49.6 | element 10 |
| 17 | 390.104 | 9.64 | air |  |
| 18 | 431.496 | 10.94 | 1.80000 / 29.8 | element 11 |
| 19 | -26.637 | 2.5 | 1.80809 / 22.8 | element 12 |
| 20 | -112.366 | 5.45 | air |  |
| 21 | -210.768 | 8.26 | 1.74950 / 35.3 | element 13 |
| 22 | -33.352 | 2.5 | 1.59282 / 68.6 | element 14 |
| 23 | -359.526 | 15 | air |  |
| 24 | infinity | 2 | 1.51633 / 64.1 | filter |
| 25 | infinity | 90.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.65758 | -2.49178E-08 | -4.46206E-13 | 1.34417E-17 | -4.76772E-22 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 | C16 | C18 | C20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -2.87716E-05 | -8.57196E-10 | 2.3807E-13 | 2.42391E-16 | 1.04092E-19 | -3.09958E-23 | -5.83044E-26 | 7.22774E-30 | 2.74484E-32 | -9.58676E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 585 | mm | 2.34 | printed | lens table of Numerical Embodiment 1 |
| bf | paraxial image distance from the last surface |  | 90.78 | mm | 0.363 | printed | Numerical Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is calculated from the printed image height of 21.64 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
