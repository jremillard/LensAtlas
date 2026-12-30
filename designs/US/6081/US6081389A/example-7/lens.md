# Zoom lens, 5 elements, 3.75 to 11 mm, f/2.85

- lens: US6081389A/example-7
- source: US6081389A
- example: Numerical example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75 to 11
- f_number: 2.85
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 5
elements with 3 aspheric surfaces. The focal length is 3.75 to 11 mm at f/2.85, with a half field of
31.5 degrees. The table gives 3 positions.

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
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 3.75 | 2.85 | 31.5 | 7.64 | 4.88 | 2.43 | 1.003053 |
| 2 | 7.37 | not given | not given | 2.55 | 2.94 | 6.37 | 1.004214 |
| 3 | 11 | not given | not given | 2.1 | 1 | 10.32 | 0.9875427 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.518 | 1 | 1.7725 / 49.6 |  |
| 2 | 2.812 | 1.52 | air | diffractive, asphere |
| 3 | 5.072 | 1.7 | 1.80518 / 25.4 |  |
| 4 | 9.18 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 4.374 | 3.25 | 1.6779 / 55.3 | asphere |
| 7 | -8.279 | 0.13 | air |  |
| 8 | -8.827 | 2 | 1.80518 / 25.4 |  |
| 9 | 20.374 | d9 | air | asphere |
| 10 | 18.507 | 1.1 | 1.51633 / 64.1 |  |
| 11 | 1586.291 | 1 | air |  |
| 12 | infinity | 3.1 | 1.51633 / 64.2 | glass block |
| 13 | infinity | d13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.282491 | -2.09075E-03 | -2.58187E-04 | 3.72765E-05 | -4.994E-06 |
| 6 | -0.203479 | -2.16103E-04 | 2.32139E-05 | -2.69331E-06 | 0 |
| 9 | -34.5356 | 3.96398E-03 | 4.44621E-04 | -4.41524E-05 | 8.49502E-06 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -2.73173E-03 | 4.79617E-04 | -3.11298E-05 | 5.39271E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | lens table of numerical example 7 in text.md |
| f_2 | focal length | position 2 | 7.37 | mm | 0.0295 | printed | lens table of numerical example 7 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.044 | printed | lens table of numerical example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the F-number and the field for the wide end only.
- The table was read by an AI from the text of the patent and traced before it was taken.
