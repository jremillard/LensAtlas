# Telephoto lens with a diffractive surface, 293.5 mm, f/2.91

- lens: US8542447B2/example-1
- source: US8542447B2
- example: Numerical Example 1, in text.md
- type: camera lens, telephoto
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.5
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.799 | 17.42 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 1170.174 | 57.54 | air |  |
| 3 | 95.497 | 10.28 | 1.48749 / 70.2 | element 2, asphere |
| 4 | -163.525 | 0.5 | 1.63555 / 22.7 | diffractive, element 3 |
| 5 | -139.346 | 2.8 | 1.80518 / 25.4 | element 4 |
| 6 | -4169.808 | 13 | air |  |
| 7 | -3960.048 | 2.1 | 1.48749 / 70.2 | element 5 |
| 8 | 49.618 | 38.66 | air |  |
| 9 | infinity | 8.51 | air | stop |
| 10 | 122.383 | 1.8 | 1.84666 / 23.8 | element 6 |
| 11 | 37.899 | 7.58 | 1.72000 / 50.2 | element 7 |
| 12 | -138.202 | 0.95 | air |  |
| 13 | 133.119 | 4.25 | 1.84666 / 23.8 | element 8 |
| 14 | -168.053 | 1.65 | 1.60311 / 60.6 | element 9 |
| 15 | 33.273 | 6.05 | air |  |
| 16 | -62.91 | 1.6 | 1.77250 / 49.6 | element 10 |
| 17 | 138.723 | 2.82 | air |  |
| 18 | infinity | 0 | air | flare stop |
| 19 | 79.073 | 9.3 | 1.61340 / 44.3 | element 11 |
| 20 | -45.556 | 2 | 1.59282 / 68.6 | element 12 |
| 21 | -281.212 | 3.8 | air |  |
| 22 | 114.45 | 6.4 | 1.61340 / 44.3 | element 13 |
| 23 | -164.077 | 8 | air |  |
| 24 | infinity | 2 | 1.51633 / 64.1 | filter |
| 25 | infinity | 56.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.704052 | 1.09837E-07 | 9.51229E-12 | 1.7128E-16 | 4.87447E-20 | 4.86819E-23 | -7.52648E-27 |
| 3 | 4.45667 | -9.89916E-07 | -3.40225E-10 | -2.6064E-15 | -2.16948E-16 | 1.56988E-19 | -8.32594E-23 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -1.10389E-04 | 1.08361E-08 | 7.3854E-13 | -8.2706E-15 | 3.92066E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.5 | mm | 1.17 | printed | lens table of Numerical Example 1 |
| bf | paraxial image distance from the last surface |  | 56.45 | mm | 0.226 | printed | Numerical Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
