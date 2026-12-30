# Zoom lens, 4 elements, 3.75 to 10.99 mm, f/2.85 to 5.65

- lens: US6081389A/example-2
- source: US6081389A
- example: Numerical example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75 to 10.99
- f_number: 2.85 to 5.65
- half_field_deg: 33.15 to 12.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 4
elements with 3 aspheric surfaces. The focal length is 3.75 to 10.99 mm at f/2.85 to 5.65, with a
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
| 1 | 3.75 | 2.85 | 33.15 | 5.83 | 4.49 | 3.79 |
| 2 | 3.97 | not given | not given | 5.11 | 4.52 | 4 |
| 3 | 10.99 | 5.65 | 12.6 | 1 | 1 | 10.91 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.132 | 0.81 | 1.7725 / 49.6 |  |
| 2 | 2.811 | 1.71 | air | diffractive, asphere |
| 3 | 5.419 | 1.8 | 1.80518 / 25.4 |  |
| 4 | 9.713 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 4.227 | 2.93 | 1.6779 / 55.3 | diffractive, asphere |
| 7 | -8.32 | 0.11 | air |  |
| 8 | -8.686 | 2.19 | 1.80518 / 25.4 |  |
| 9 | 37.319 | d9 | air | asphere |
| 10 | infinity | 3.1 | 1.51633 / 64.2 | glass block |
| 11 | infinity | 1.23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.0064777 | -4.1827E-03 | 2.6746E-04 | -1.2885E-04 | 0 |
| 6 | -0.23713 | -3.1247E-05 | 3.9925E-05 | -2.5763E-06 | 0 |
| 9 | -15.1757 | 4.14203E-03 | 4.8077E-04 | -4.04006E-05 | 1.12205E-05 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -5.4584E-04 | 9.4121E-04 | -5.9003E-04 | 1.4027E-04 | -1.0907E-05 |
| 6 | -1.3222E-03 | -5.1123E-05 | 4.007E-05 | -4.997E-06 | 2.6442E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | lens table of numerical example 2 in text.md |
| f_2 | focal length | position 2 | 3.97 | mm | 0.0159 | printed | lens table of numerical example 2 in text.md |
| f_3 | focal length | position 3 | 10.99 | mm | 0.044 | printed | lens table of numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the F-number and the field of the two ends.
- The last space is the printed one (1.23).
- The table was read by an AI from the text of the patent and traced before it was taken.
