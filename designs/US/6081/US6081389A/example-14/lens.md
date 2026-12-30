# Zoom lens, 11 elements, 33.22 to 42.12 mm, f/1.8 to 2.07

- lens: US6081389A/example-14
- source: US6081389A
- example: Numerical example 14, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.22 to 42.12
- f_number: 1.8 to 2.07
- half_field_deg: 27.1 to 21.98
- wavelength_um: 0.55
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 11
elements with spherical surfaces only. The focal length is 33.22 to 42.12 mm at f/1.8 to 2.07, with
a half field of 27.1 to 21.98 degrees. The table gives 3 positions.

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
| 1 | 33.22 | 1.8 | 27.1 | 11.1 | 20.02 | 5.23 | 1 | 9.643147 |
| 2 | 36.72 | not given | not given | 5.67 | 24.44 | 5.57 | 1.66 | 9.649307 |
| 3 | 42.12 | 2.07 | 21.98 | 1.58 | 30.51 | 3.09 | 2.17 | 9.64847 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.471 | 7.3 | 1.51805 / 64.1 |  |
| 2 | -150.853 | 0.2 | air |  |
| 3 | 123.856 | 2.2 | 1.51805 / 64.1 | diffractive |
| 4 | 23.512 | 12.55 | air |  |
| 5 | -30.818 | 2 | 1.51805 / 64.1 |  |
| 6 | 40.912 | 3.18 | air |  |
| 7 | 59.942 | 5 | 1.72305 / 50.2 |  |
| 8 | -91.111 | d8 | air |  |
| 9 | 63.992 | 7 | 1.69948 / 55.5 |  |
| 10 | -32.801 | 1.4 | 1.81185 / 25.4 |  |
| 11 | -60.063 | d11 | air | stop |
| 12 | -31.727 | 1.3 | 1.51805 / 64.1 |  |
| 13 | 68.198 | d13 | air |  |
| 14 | -378.228 | 13 | 1.69948 / 55.5 |  |
| 15 | -21.251 | 2 | 1.81185 / 25.4 |  |
| 16 | -40.023 | 0.2 | air |  |
| 17 | 132.292 | 7 | 1.60524 / 60.6 |  |
| 18 | -100.879 | d18 | air |  |
| 19 | 68.011 | 7 | 1.60524 / 60.6 |  |
| 20 | 510.719 | 7.1 | air |  |
| 21 | infinity | 32 | 1.51805 / 64.2 | glass block |
| 22 | infinity | d22 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 2.54526E-04 | -3.86445E-07 | 5.88535E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.22 | mm | 0.133 | printed | lens table of numerical example 14 in text.md |
| f_2 | focal length | position 2 | 36.72 | mm | 0.147 | printed | lens table of numerical example 14 in text.md |
| f_3 | focal length | position 3 | 42.12 | mm | 0.168 | printed | lens table of numerical example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last glass of the text stands in the row of space 20 (7.10). It belongs to the next row, space
  21 (32.00), the glass block of all other examples. With it the focal lengths are right within 0.05
  percent and the image stays at one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
