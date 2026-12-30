# Telephoto lens with a diffractive surface, 293.49 mm, f/2.91

- lens: US8654456B2/example-6
- source: US8654456B2
- example: Numerical Example 6, in text.md
- type: camera lens, telephoto
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.49
- f_number: 2.91
- half_field_deg: 4.22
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
- Half field: 4.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.481 | 18.06 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 588.561 | 66.87 | air |  |
| 3 | -1440.618 | 2.8 | 2.00330 / 28.3 | element 2, asphere |
| 4 | 182.561 | 4.99 | 1.51742 / 52.4 | diffractive, element 3 |
| 5 | -2033.809 | 30.05 | air |  |
| 6 | 86.814 | 5 | 1.51742 / 52.4 | element 4, asphere |
| 7 | 233.323 | 11.06 | air |  |
| 8 | infinity | 8.51 | air | stop |
| 9 | 440.225 | 1.8 | 1.84666 / 23.8 | element 5 |
| 10 | 36.891 | 6.95 | 1.72000 / 50.2 | element 6 |
| 11 | -198.672 | 0.95 | air |  |
| 12 | 191.578 | 4.25 | 1.84666 / 23.8 | element 7 |
| 13 | -64.646 | 1.65 | 1.60311 / 60.6 | element 8 |
| 14 | 42.739 | 6.32 | air |  |
| 15 | -50.099 | 1.6 | 1.77250 / 49.6 | element 9 |
| 16 | 103.354 | 2.82 | air |  |
| 17 | infinity | 7.04 | air |  |
| 18 | 127.502 | 9.3 | 1.61340 / 44.3 | element 10 |
| 19 | -51.101 | 2 | 1.59282 / 68.6 | element 11 |
| 20 | -103.589 | 2 | air |  |
| 21 | 161.463 | 5 | 1.61340 / 44.3 | element 12, asphere |
| 22 | -181.756 | 8 | air |  |
| 23 | infinity | 2 | 1.51633 / 64.1 | filter |
| 24 | infinity | 62.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.44299 | 3.11191E-07 | 7.16264E-12 | 6.261E-15 | -2.26475E-18 | 5.67202E-22 | -4.70118E-26 |
| 3 | 906.066 | -3.62723E-07 | 7.34584E-11 | -3.0587E-13 | 4.45187E-16 | -3.25205E-19 | 9.90121E-23 |
| 6 | 4.29206 | -7.29665E-07 | -2.49292E-10 | -3.54999E-13 | 0 | 0 | 0 |
| 21 | 0.100536 | -4.2329E-07 | -6.9732E-11 | -5.10808E-14 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -9.46831E-05 | -1.79365E-08 | 5.2074E-11 | -1.01184E-13 | 5.3047E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.49 | mm | 1.17 | printed | lens table of Numerical Example 6 |
| bf | paraxial image distance from the last surface |  | 62.89 | mm | 0.252 | printed | Numerical Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
