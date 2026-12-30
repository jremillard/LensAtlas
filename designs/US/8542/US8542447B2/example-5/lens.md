# Telephoto lens with a diffractive surface, 584.84 mm, f/4.12

- lens: US8542447B2/example-5
- source: US8542447B2
- example: Numerical Example 5, in text.md
- type: camera lens, telephoto
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 584.84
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
| 1 | 133.427 | 24.67 | 1.48749 / 70.2 | element 1, asphere |
| 2 | -1019.993 | 2 | 1.63555 / 22.7 | element 2 |
| 3 | -586.946 | 5.8 | 1.80809 / 22.8 | element 3 |
| 4 | -1412.474 | 130 | air |  |
| 5 | 642.329 | 7 | 1.48749 / 70.2 | element 4, asphere |
| 6 | -213.297 | 5 | 1.80809 / 22.8 | diffractive, element 5 |
| 7 | -2512.873 | 26.05 | air |  |
| 8 | -8474.083 | 3.6 | 1.58144 / 40.8 | element 6 |
| 9 | 90.9 | 49 | air |  |
| 10 | infinity | 7.01 | air | stop |
| 11 | -803.223 | 2 | 1.84666 / 23.8 | element 7 |
| 12 | 33.607 | 8.17 | 1.61340 / 44.3 | element 8 |
| 13 | -65.822 | 1.98 | air |  |
| 14 | -78.42 | 3.66 | 1.84666 / 23.8 | element 9 |
| 15 | -33.715 | 1.65 | 1.60311 / 60.6 | element 10 |
| 16 | -199.945 | 2 | air |  |
| 17 | -70.848 | 1.6 | 1.80400 / 46.6 | element 11 |
| 18 | 87.764 | 3.55 | air |  |
| 19 | 75.353 | 5.3 | 1.69895 / 30.1 | element 12 |
| 20 | -111.716 | 12.85 | air |  |
| 21 | 207.345 | 4 | 1.69895 / 30.1 | element 13 |
| 22 | -5036.36 | 14 | air |  |
| 23 | infinity | 2 | 1.51633 / 64.1 | filter |
| 24 | infinity | 91.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0172083 | -2.19607E-08 | -1.56152E-12 | 1.38863E-16 | -3.17443E-20 | 1.62842E-24 | 2.03719E-30 |
| 5 | 93.7997 | -2.48472E-07 | 3.84656E-11 | -7.30184E-14 | 3.15535E-17 | 2.12258E-20 | -1.64997E-23 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 6 | -1.00227E-04 | 1.95086E-09 | -3.95065E-12 | 7.11598E-15 | -3.56779E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 584.84 | mm | 2.34 | printed | lens table of Numerical Example 5 |
| bf | paraxial image distance from the last surface |  | 91.37 | mm | 0.365 | printed | Numerical Example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C10 of the diffractive surface is printed as "-3.567.79 x 10^-18". It is read as -3.56779E-18.
- The table was read by an AI from the text of the patent and traced before it was taken.
