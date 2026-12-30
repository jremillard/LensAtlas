# Telephoto lens with a diffractive surface, 16 elements, 195.9 mm, f/2.05

- lens: US11249321B2/example-4
- source: US11249321B2
- example: Numerical example 4, table 4 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195.9
- f_number: 2.05
- half_field_deg: 6.3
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
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 6.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.068 | 20.71 | 1.4875 / 70.2 | asphere |
| 2 | 643.847 | 37 | air |  |
| 3 | 64.836 | 16.86 | 1.4875 / 70.2 | asphere |
| 4 | -106.833 | 0.002 | 1.5660 / 19.0 |  |
| 5 | -106.833 | 0.05 | 1.6190 / 43.2 | diffractive |
| 6 | -106.833 | 3.95 | 1.6727 / 32.1 |  |
| 7 | 267.129 | 7.51 | air |  |
| 8 | 3209.381 | 5.34 | 1.8081 / 22.8 |  |
| 9 | -251.49 | 3 | 1.7292 / 54.7 |  |
| 10 | 52.944 | 25.1 | air |  |
| 11 | infinity | 4.44 | air | stop |
| 12 | 100.674 | 2.1 | 1.8081 / 22.8 | asphere |
| 13 | 47.692 | 8.03 | 1.7725 / 49.6 |  |
| 14 | -577.611 | 2.89 | air |  |
| 15 | -160.477 | 1.75 | 1.6968 / 55.5 |  |
| 16 | 50.108 | 2.99 | air |  |
| 17 | 195.498 | 4.88 | 1.8467 / 23.8 |  |
| 18 | -122.15 | 1.8 | 1.5407 / 47.2 |  |
| 19 | 71.436 | 3.12 | air |  |
| 20 | 81.909 | 4.69 | 1.7200 / 43.7 |  |
| 21 | -246.705 | 2 | 1.8081 / 22.8 |  |
| 22 | 188.446 | 0.2 | air |  |
| 23 | 70.535 | 5.76 | 1.8830 / 40.8 |  |
| 24 | -1243.51 | 3.4 | air |  |
| 25 | infinity | 2.2 | 1.5163 / 64.1 |  |
| 26 | infinity | 56.05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.294671 | -2.65433E-08 | -1.12941E-11 | -1.23216E-15 | -9.03682E-19 | 2.64633E-22 | -8.68831E-26 |
| 3 | 0 | -4.13485E-07 | -1.01773E-10 | -4.0982E-14 | -1.35393E-16 | 1.46462E-19 | 0 |
| 12 | 2.40879 | 8.23477E-07 | -1.07278E-09 | 7.33823E-12 | -1.88191E-14 | 1.75521E-17 | 0 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | -1.13342E-04 | 3.23399E-08 | -1.50255E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195.9 | mm | 0.784 | printed | Numerical example 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays through the outer fifth of the pupil miss the focus on the axis by up to 1.5 mm; inside 60 %
  of the pupil they meet within 0.001 mm. The sister example 5 has a term A14 at surface 3 which is
  missing here. With A14 = -5.7E-23 (found by ray tracing, not printed) all rays meet within 0.006
  mm. The lens is written as printed, without this term.
- The table was read by an AI from the text of the patent and traced before it was taken.
