# Zoom lens, 12 elements, 33.25 to 42.31 mm, f/1.8 to 2.07

- lens: US6081389A/example-16
- source: US6081389A
- example: Numerical example 16, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.25 to 42.31
- f_number: 1.8 to 2.07
- half_field_deg: 27.1 to 21.89
- wavelength_um: 0.55
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 12
elements with spherical surfaces only. The focal length is 33.25 to 42.31 mm at f/1.8 to 2.07, with
a half field of 27.1 to 21.89 degrees. The table gives 3 positions.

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
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.25 | 1.8 | 27.1 | 11.19 | 18.69 | 5.95 | 1 | 9.491054 |
| 2 | 37.1 | not given | not given | 5.82 | 23.4 | 5.83 | 1.77 | 9.490071 |
| 3 | 42.31 | 2.07 | 21.89 | 1.64 | 29.36 | 3.46 | 2.36 | 9.474644 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.274 | 7.3 | 1.51805 / 64.1 |  |
| 2 | -173.754 | 0.2 | air |  |
| 3 | 134.762 | 2.2 | 1.51805 / 64.1 | diffractive |
| 4 | 22.231 | 13.01 | air |  |
| 5 | -29.89 | 2 | 1.51805 / 64.1 |  |
| 6 | 35.723 | 0.96 | air |  |
| 7 | 40.813 | 6 | 1.72305 / 50.2 |  |
| 8 | -103.044 | d8 | air |  |
| 9 | infinity | 1.5 | 1.51805 / 64.1 | diffractive |
| 10 | infinity | 0.5 | air |  |
| 11 | 68.588 | 7 | 1.69948 / 55.5 |  |
| 12 | -59.096 | 1.4 | 1.81185 / 25.4 |  |
| 13 | -68.564 | d13 | air | stop |
| 14 | -32.062 | 1.3 | 1.48898 / 70.2 |  |
| 15 | 73.326 | d15 | air |  |
| 16 | -174.341 | 12.5 | 1.69948 / 55.5 |  |
| 17 | -21.251 | 2 | 1.81185 / 25.4 |  |
| 18 | -38.132 | 0.2 | air |  |
| 19 | 102.962 | 6 | 1.60524 / 60.6 |  |
| 20 | -127.656 | d20 | air |  |
| 21 | 68.423 | 6 | 1.60524 / 60.6 |  |
| 22 | 406.902 | 7.1 | air |  |
| 23 | infinity | 32 | 1.51805 / 64.2 | glass block |
| 24 | infinity | d24 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 5.27641E-04 | -7.27557E-07 | 8.5118E-10 |
| 9 | -6.51658E-04 | 4.44622E-07 | 3.02396E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.25 | mm | 0.133 | printed | lens table of numerical example 16 in text.md |
| f_2 | focal length | position 2 | 37.1 | mm | 0.148 | printed | lens table of numerical example 16 in text.md |
| f_3 | focal length | position 3 | 42.31 | mm | 0.169 | printed | lens table of numerical example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
