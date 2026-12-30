# Telephoto lens with a diffractive surface, 584.93 mm, f/4.12

- lens: US8654456B2/example-4
- source: US8654456B2
- example: Numerical Example 4, in text.md
- type: camera lens, telephoto
- elements: 14
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 584.93
- f_number: 4.12
- half_field_deg: 2.12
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
- Half field: 2.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.384 | 25.06 | 1.48749 / 70.2 | element 1, asphere |
| 2 | -706.456 | 5.8 | 1.80000 / 29.8 | diffractive, element 2 |
| 3 | -1368.83 | 130 | air |  |
| 4 | 135.666 | 7 | 1.43387 / 95.1 | element 3, asphere |
| 5 | -194.646 | 5 | 1.74950 / 35.3 | element 4 |
| 6 | 454.876 | 26.05 | air |  |
| 7 | 2544.378 | 2 | 1.80809 / 22.8 | element 5 |
| 8 | -2797.798 | 3.3 | 1.88300 / 40.8 | element 6 |
| 9 | 126.559 | 49 | air |  |
| 10 | infinity | 7.01 | air | stop |
| 11 | 240.831 | 2 | 1.84666 / 23.8 | element 7 |
| 12 | 35.958 | 6.25 | 1.61340 / 44.3 | element 8 |
| 13 | -95.144 | 1.98 | air |  |
| 14 | -208.365 | 1.95 | 1.84666 / 23.8 | element 9 |
| 15 | -98.117 | 1.65 | 1.60311 / 60.6 | element 10 |
| 16 | 56.274 | 3.31 | air |  |
| 17 | -106.364 | 1.6 | 1.80400 / 46.6 | element 11 |
| 18 | 225.56 | 3.55 | air |  |
| 19 | 91.8 | 3.89 | 1.61340 / 44.3 | element 12 |
| 20 | -190.34 | 13.33 | air |  |
| 21 | 186.53 | 2 | 1.74950 / 35.3 | element 13 |
| 22 | 108.521 | 4 | 1.80809 / 22.8 | element 14 |
| 23 | -205.026 | 12 | air |  |
| 24 | infinity | 2 | 1.51633 / 64.1 | filter |
| 25 | infinity | 82.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.2612 | -3.21156E-08 | -1.77315E-12 | -5.84324E-17 | -1.28282E-20 | 9.26465E-25 | -8.46983E-29 |
| 4 | 2.50912 | -2.59429E-07 | -2.33712E-11 | -3.16046E-14 | 3.49986E-17 | -1.59925E-20 | 1.34624E-24 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -2.05427E-05 | 3.51912E-10 | -1.61132E-14 | 3.48003E-18 | -3.22948E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 584.93 | mm | 2.34 | printed | lens table of Numerical Example 4 |
| bf | paraxial image distance from the last surface |  | 82.07 | mm | 0.328 | printed | Numerical Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
