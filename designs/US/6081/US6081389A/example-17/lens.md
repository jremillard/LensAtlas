# Zoom lens, 11 elements, 33.3 to 42.33 mm, f/1.8 to 2.06

- lens: US6081389A/example-17
- source: US6081389A
- example: Numerical example 17, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.3 to 42.33
- f_number: 1.8 to 2.06
- half_field_deg: 27.05 to 21.38
- wavelength_um: 0.55
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 11
elements with spherical surfaces only. The focal length is 33.3 to 42.33 mm at f/1.8 to 2.06, with a
half field of 27.05 to 21.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is taken as that of 550 nm: 1.51805, 1.81185 and 1.69948 are the values there of
  glasses that example 13 and others print at the d line with 1.51633, 1.80518 and similar. The
  patent does not say so. The Abbe number is the printed one.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... in mm at the design
  wavelength, taken as 550 nm, first order. At another wavelength λ the path is φ λ / 0.55. A
  negative C2 focuses. The patent numbers the terms C1, C2 and so on. Here the number is the power
  of r.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.3 | 1.8 | 27.05 | 11.27 | 21.33 | 6.17 | 1 | 9.625234 |
| 2 | 37.85 | not given | not given | 5.56 | 27.04 | 5.21 | 1.96 | 9.65805 |
| 3 | 42.33 | 2.06 | 21.38 | 1.25 | 31.35 | 3.58 | 3.59 | 9.690795 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.031 | 9 | 1.51805 / 64.1 |  |
| 2 | -237.395 | 0.4 | air |  |
| 3 | 132.374 | 2.2 | 1.51805 / 64.1 | diffractive |
| 4 | 23.785 | 12.91 | air |  |
| 5 | -34.574 | 2 | 1.51805 / 64.1 |  |
| 6 | 41.772 | 5.18 | air |  |
| 7 | 66.677 | 5 | 1.72305 / 50.2 | diffractive |
| 8 | -144.908 | d8 | air |  |
| 9 | 68.753 | 7 | 1.69948 / 55.5 |  |
| 10 | -29.259 | 1.4 | 1.81185 / 25.4 |  |
| 11 | -58.639 | d11 | air | stop |
| 12 | -30.217 | 1.3 | 1.48898 / 70.2 |  |
| 13 | 79.64 | d13 | air |  |
| 14 | -935.943 | 13 | 1.69948 / 55.5 |  |
| 15 | -21.251 | 2 | 1.81185 / 25.4 |  |
| 16 | -37.51 | 0.2 | air |  |
| 17 | 93.028 | 6 | 1.60524 / 60.6 |  |
| 18 | -176.394 | d18 | air |  |
| 19 | 60.531 | 6 | 1.60524 / 60.6 |  |
| 20 | 124.077 | 7.1 | air |  |
| 21 | infinity | 32 | 1.51805 / 64.2 | glass block |
| 22 | infinity | d22 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 4.66063E-04 | -4.55072E-07 | 5.17981E-10 |
| 7 | 1.7963E-05 | 2.26701E-07 | -1.32203E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.3 | mm | 0.133 | printed | lens table of numerical example 17 in text.md |
| f_2 | focal length | position 2 | 37.85 | mm | 0.151 | printed | lens table of numerical example 17 in text.md |
| f_3 | focal length | position 3 | 42.33 | mm | 0.169 | printed | lens table of numerical example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
