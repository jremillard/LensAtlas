# Telephoto lens with a diffractive surface, 16 elements, 196.4 mm, f/2.05

- lens: US11249321B2/example-5
- source: US11249321B2
- example: Numerical example 5, table 5 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 196.4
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
| 1 | 76.59 | 22.07 | 1.4875 / 70.2 | asphere |
| 2 | 577.345 | 37 | air |  |
| 3 | 68.307 | 16.1 | 1.5378 / 74.7 | asphere |
| 4 | -104.952 | 0.005 | 1.4799 / 21.7 |  |
| 5 | -104.952 | 0.05 | 1.5242 / 51.6 | diffractive |
| 6 | -104.952 | 3.95 | 1.7380 / 32.3 |  |
| 7 | 261.364 | 7.51 | air |  |
| 8 | 4389.915 | 3.76 | 1.8929 / 20.4 |  |
| 9 | -357.754 | 3 | 1.7292 / 54.7 |  |
| 10 | 52.588 | 26.13 | air |  |
| 11 | infinity | 4.44 | air | stop |
| 12 | 81.722 | 2.1 | 1.8081 / 22.8 | asphere |
| 13 | 47.021 | 7.57 | 1.7725 / 49.6 |  |
| 14 | 1282.624 | 2.89 | air |  |
| 15 | -386.649 | 1.75 | 1.6968 / 55.5 |  |
| 16 | 47.511 | 2.97 | air |  |
| 17 | 230.898 | 4.72 | 1.8467 / 23.8 |  |
| 18 | -120.061 | 1.8 | 1.5407 / 47.2 |  |
| 19 | 62.398 | 3.12 | air |  |
| 20 | 71.396 | 5.78 | 1.7200 / 43.7 |  |
| 21 | -260.885 | 2 | 1.8081 / 22.8 |  |
| 22 | 187.059 | 0.2 | air |  |
| 23 | 67.544 | 5.42 | 1.8830 / 40.8 |  |
| 24 | 745.89 | 3.4 | air |  |
| 25 | infinity | 2.2 | 1.5163 / 64.1 |  |
| 26 | infinity | 54 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.26203 | -3.96383E-08 | -1.15385E-11 | -1.45058E-15 | -1.53259E-18 | 5.53728E-22 | -1.45712E-25 |
| 3 | 0 | -3.77246E-07 | -1.31037E-10 | 5.75632E-14 | -2.71228E-16 | 2.43543E-19 | -8.48835E-23 |
| 12 | 0.732909 | 9.05629E-07 | -1.17485E-09 | 7.56204E-12 | -1.88342E-14 | 1.72746E-17 | 0 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | -8.84624E-05 | 3.09506E-08 | -1.6365E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 196.4 | mm | 0.786 | printed | Numerical example 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
