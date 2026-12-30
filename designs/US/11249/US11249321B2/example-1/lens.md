# Telephoto lens with a diffractive surface, 18 elements, 780 mm, f/5.8

- lens: US11249321B2/example-1
- source: US11249321B2
- example: Numerical example 1, table 1 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 780.0
- f_number: 5.8
- half_field_deg: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A fast telephoto lens by Canon with a diffractive surface (surface 5) between two thin resin layers
in the cemented second element. The plane plate in front of the image stands for filters.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 587.56 nm, first order. A negative C2 focuses. The numbers are those of the patent.

## System

- Object at infinity.
- Stop: surface 11.
- F-number 5.8 (focal length divided by entrance pupil diameter).
- Half field: 1.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.485 | 16.4 | 1.4875 / 70.2 | asphere |
| 2 | 600.728 | 144.94 | air |  |
| 3 | 85.67 | 13.09 | 1.4970 / 81.5 | asphere |
| 4 | -320.403 | 0.002 | 1.5660 / 19.0 |  |
| 5 | -320.403 | 0.05 | 1.6199 / 43.2 | diffractive |
| 6 | -320.403 | 3.5 | 2.0033 / 28.3 |  |
| 7 | 648.053 | 2.88 | air |  |
| 8 | 679.319 | 2.34 | 1.8081 / 22.8 |  |
| 9 | 584.762 | 3.2 | 1.8348 / 42.7 |  |
| 10 | 134.826 | 86.48 | air | asphere |
| 11 | infinity | 34.82 | air | stop |
| 12 | 76.077 | 4.06 | 1.8081 / 22.8 |  |
| 13 | -67.737 | 1.5 | 1.8348 / 42.7 |  |
| 14 | 69.304 | 9.24 | air |  |
| 15 | 142.465 | 3.69 | 1.8467 / 23.9 |  |
| 16 | -94.529 | 2.5 | 1.6056 / 43.7 |  |
| 17 | 64.379 | 2.5 | air |  |
| 18 | -132.204 | 2 | 1.8040 / 46.6 |  |
| 19 | 78.22 | 5.7 | air |  |
| 20 | 44.962 | 6.66 | 1.7380 / 32.3 | asphere |
| 21 | -65.436 | 0.4 | air |  |
| 22 | -57.768 | 3 | 1.8929 / 20.4 |  |
| 23 | 40.092 | 7.4 | 1.6134 / 44.3 |  |
| 24 | -80.41 | 9.15 | air |  |
| 25 | 62 | 11.57 | 1.5673 / 42.8 |  |
| 26 | -22.748 | 2 | 1.5952 / 67.7 |  |
| 27 | 61.925 | 25 | air |  |
| 28 | infinity | 4.4 | 1.5163 / 64.1 |  |
| 29 | infinity | 77.59 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.0142907 | -2.3566E-09 | -2.78502E-13 | -3.73974E-18 | -1.71054E-21 | 0 |
| 3 | -1.88438 | 3.0807E-07 | -9.77306E-13 | -3.5677E-15 | 1.58909E-18 | -4.86078E-22 |
| 10 | -2.05982 | 8.09083E-08 | 5.54689E-12 | -3.18893E-15 | 4.15591E-19 | 0 |
| 20 | 1.19638 | -1.76591E-06 | -8.99919E-10 | 7.80397E-13 | 8.3562E-17 | 0 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | -4.03065E-05 | 2.26824E-09 | -9.56622E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 780 | mm | 3.12 | printed | Numerical example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the same number (-1.71054e-21) for A10 and A12 of surface 1. With this A12 the
  edge rays do not even reach the image. Without it all rays of the axis meet within 0.0005 mm, so
  A12 is a misprint and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
