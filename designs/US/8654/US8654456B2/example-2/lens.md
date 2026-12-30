# Telephoto lens with a diffractive surface, 293.96 mm, f/2.91

- lens: US8654456B2/example-2
- source: US8654456B2
- example: Numerical Example 2, in text.md
- type: camera lens, telephoto
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.96
- f_number: 2.91
- half_field_deg: 4.21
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.927 | 17.94 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 1186.415 | 61.14 | air |  |
| 3 | 86.306 | 11.57 | 1.48749 / 70.2 | element 2, asphere |
| 4 | -140.848 | 2.8 | 2.00330 / 28.3 | diffractive, element 3 |
| 5 | -723.961 | 10.93 | air |  |
| 6 | -43402.908 | 2.1 | 1.51823 / 58.9 | element 4 |
| 7 | 52.105 | 34.47 | air |  |
| 8 | infinity | 8.51 | air | stop |
| 9 | 109.975 | 1.8 | 1.80809 / 22.8 | element 5 |
| 10 | 41.799 | 7.24 | 1.72916 / 54.7 | element 6 |
| 11 | -184.309 | 0.95 | air |  |
| 12 | 148.604 | 4.25 | 1.84666 / 23.8 | element 7 |
| 13 | -128.209 | 1.65 | 1.59282 / 68.6 | element 8 |
| 14 | 37.987 | 5.25 | air |  |
| 15 | -83.062 | 1.6 | 1.83481 / 42.7 | element 9 |
| 16 | 79.965 | 2.82 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | 94.003 | 9.3 | 1.61340 / 44.3 | element 10 |
| 19 | -36.605 | 2 | 1.59282 / 68.6 | element 11 |
| 20 | -433.023 | 5.02 | air |  |
| 21 | 85.821 | 6.64 | 1.61340 / 44.3 | element 12 |
| 22 | -207.224 | 8 | air |  |
| 23 | infinity | 2 | 1.51633 / 64.1 | filter |
| 24 | infinity | 58.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.742329 | 1.08216E-07 | 8.3157E-12 | -1.01602E-15 | 1.29395E-18 | -4.35175E-22 | 5.59426E-26 |
| 3 | 4.20089 | -1.0771E-06 | -4.62181E-10 | 1.46055E-14 | -5.14653E-16 | 5.13399E-19 | -3.05151E-22 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -1.1769E-04 | 2.72326E-08 | -4.523E-11 | 4.58985E-14 | -1.72277E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.96 | mm | 1.18 | printed | lens table of Numerical Example 2 |
| bf | paraxial image distance from the last surface |  | 58.8 | mm | 0.235 | printed | Numerical Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
