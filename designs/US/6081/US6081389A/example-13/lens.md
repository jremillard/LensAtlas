# Zoom lens, 12 elements, 33.31 to 42.11 mm, f/1.8 to 2.1

- lens: US6081389A/example-13
- source: US6081389A
- example: Numerical example 13, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.31 to 42.11
- f_number: 1.8 to 2.1
- half_field_deg: 27.05 to 22
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 12
elements with spherical surfaces only. The focal length is 33.31 to 42.11 mm at f/1.8 to 2.1, with a
half field of 27.05 to 22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... in mm at the design
  wavelength, 587.6 nm, first order. At another wavelength λ the path is φ λ / 0.5876. A negative C2
  focuses. The patent numbers the terms C1, C2 and so on. Here the number is the power of r.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.31 | 1.8 | 27.05 | 10.31 | 10.98 | 11.53 | 1 | 9.624883 |
| 2 | 37.7 | not given | not given | 7.62 | 15.59 | 8.47 | 2.14 | 9.624695 |
| 3 | 42.11 | 2.1 | 22 | 5.59 | 20.1 | 5.13 | 3 | 9.627844 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.48 | 7.3 | 1.51633 / 64.1 |  |
| 2 | -215.459 | 0.2 | air |  |
| 3 | 127.474 | 2.2 | 1.51633 / 64.1 | diffractive |
| 4 | 27.091 | 10.34 | air |  |
| 5 | -45.89 | 2 | 1.51633 / 64.1 |  |
| 6 | 41.527 | d6 | air |  |
| 7 | 97.271 | 5 | 1.72 / 50.2 |  |
| 8 | -100.178 | 14.08 | air |  |
| 9 | 51.381 | 8 | 1.6968 / 55.5 |  |
| 10 | -38.917 | 1.4 | 1.80518 / 25.4 |  |
| 11 | -76.413 | d11 | air | stop |
| 12 | -44.205 | 1.3 | 1.51633 / 64.1 |  |
| 13 | 34.093 | 2.5 | 1.80518 / 25.4 |  |
| 14 | 41.389 | d14 | air |  |
| 15 | -521.769 | 12 | 1.6968 / 55.5 |  |
| 16 | -20.868 | 2 | 1.80518 / 25.4 |  |
| 17 | -45.034 | 0.2 | air |  |
| 18 | 337.807 | 5 | 1.60311 / 60.6 |  |
| 19 | -99.198 | d19 | air |  |
| 20 | 57.149 | 6 | 1.60311 / 60.6 |  |
| 21 | 190.809 | 7.1 | air |  |
| 22 | infinity | 32 | 1.51633 / 64.2 | glass block |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 9.78669E-05 | -2.01981E-07 | 2.71608E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.31 | mm | 0.133 | printed | lens table of numerical example 13 in text.md |
| f_2 | focal length | position 2 | 37.7 | mm | 0.151 | printed | lens table of numerical example 13 in text.md |
| f_3 | focal length | position 3 | 42.11 | mm | 0.168 | printed | lens table of numerical example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints "Fno = 1.18~2.1". It is read as 1:1.8 to 2.1, as in examples 14 to 17.
- The table was read by an AI from the text of the patent and traced before it was taken.
