# Zoom lens, 4 elements, 3.75 to 10.99 mm, f/2.85 to 5.66

- lens: US6081389A/example-1
- source: US6081389A
- example: Numerical example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75 to 10.99
- f_number: 2.85 to 5.66
- half_field_deg: 33.15 to 12.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 4
elements with 3 aspheric surfaces. The focal length is 3.75 to 10.99 mm at f/2.85 to 5.66, with a
half field of 33.15 to 12.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... in mm at the design
  wavelength, 587.6 nm, first order. At another wavelength λ the path is φ λ / 0.5876. A negative C2
  focuses. The patent numbers the terms C1, C2 and so on. Here the number is the power of r.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/6
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 3.75 | 2.85 | 33.15 | 5.87 | 4.4 | 3.82 |
| 2 | 3.88 | not given | not given | 5.28 | 4.58 | 3.95 |
| 3 | 10.99 | 5.66 | 12.6 | 1 | 1 | 10.98 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.087 | 0.81 | 1.7725 / 49.6 |  |
| 2 | 2.828 | 1.76 | air | asphere |
| 3 | 5.459 | 1.81 | 1.80518 / 25.4 |  |
| 4 | 9.662 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 4.225 | 2.88 | 1.6779 / 55.3 | diffractive, asphere |
| 7 | -8.33 | 0.12 | air |  |
| 8 | -8.807 | 2.2 | 1.80518 / 25.4 |  |
| 9 | 34.023 | d9 | air | asphere |
| 10 | infinity | 3.1 | 1.51633 / 64.2 | glass block |
| 11 | infinity | 1.22 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.159475 | -2.14175E-03 | -2.76791E-04 | 1.5114E-05 | -5.24174E-06 |
| 6 | -0.2425 | -2.7379E-05 | 3.8825E-05 | -2.9183E-06 | 0 |
| 9 | 8.17051 | 4.16531E-03 | 4.46491E-04 | -2.84128E-05 | 9.74972E-06 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 6 | -1.3245E-03 | -5.4809E-05 | 4.3827E-05 | -5.696E-06 | 2.9931E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | lens table of numerical example 1 in text.md |
| f_2 | focal length | position 2 | 3.88 | mm | 0.0155 | printed | lens table of numerical example 1 in text.md |
| f_3 | focal length | position 3 | 10.99 | mm | 0.044 | printed | lens table of numerical example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the F-number and the field of the two ends.
- The last space is the printed one (1.22).
- The table was read by an AI from the text of the patent and traced before it was taken.
