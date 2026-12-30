# Zoom lens, 11 elements, 33.37 to 42.28 mm, f/1.8 to 2.09

- lens: US6081389A/example-15
- source: US6081389A
- example: Numerical example 15, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.37 to 42.28
- f_number: 1.8 to 2.09
- half_field_deg: 27 to 21
- wavelength_um: 0.55
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 11
elements with spherical surfaces only. The focal length is 33.37 to 42.28 mm at f/1.8 to 2.09, with
a half field of 27 to 21 degrees. The table gives 3 positions.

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
| 1 | 33.37 | 1.8 | 27 | 10.13 | 19.69 | 7.07 | 1 | 9.631887 |
| 2 | 37.19 | not given | not given | 5.26 | 24.85 | 6.35 | 1.44 | 9.63731 |
| 3 | 42.28 | 2.09 | 21 | 1.58 | 31.02 | 3.52 | 1.76 | 9.658395 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.975 | 7.3 | 1.51805 / 64.1 |  |
| 2 | -163.245 | 0.2 | air |  |
| 3 | 146.222 | 2.2 | 1.51805 / 64.1 | diffractive |
| 4 | 22.688 | 11.73 | air |  |
| 5 | -32.876 | 2 | 1.51805 / 64.1 |  |
| 6 | 44.145 | 3.12 | air |  |
| 7 | 60.547 | 5 | 1.72305 / 50.2 |  |
| 8 | -94.905 | d8 | air |  |
| 9 | 64.61 | 7 | 1.69948 / 55.5 |  |
| 10 | -33.125 | 1.4 | 1.81185 / 25.4 |  |
| 11 | -63.703 | d11 | air | stop |
| 12 | -33.174 | 1.3 | 1.48898 / 70.2 |  |
| 13 | 70.12 | d13 | air |  |
| 14 | -697.326 | 13 | 1.69948 / 55.5 |  |
| 15 | -21.251 | 2 | 1.81185 / 25.4 |  |
| 16 | -39.476 | 0.2 | air |  |
| 17 | 128.348 | 6 | 1.60524 / 60.6 |  |
| 18 | -109.879 | d18 | air |  |
| 19 | 50.848 | 6 | 1.60524 / 60.6 | diffractive |
| 20 | 91.643 | 7.1 | air |  |
| 21 | infinity | 32 | 1.51805 / 64.2 | glass block |
| 22 | infinity | d22 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 2.8858E-04 | -5.05548E-07 | 1.02969E-09 |
| 19 | -6.31175E-05 | 1.97625E-07 | -1.0156E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.37 | mm | 0.133 | printed | lens table of numerical example 15 in text.md |
| f_2 | focal length | position 2 | 37.19 | mm | 0.149 | printed | lens table of numerical example 15 in text.md |
| f_3 | focal length | position 3 | 42.28 | mm | 0.169 | printed | lens table of numerical example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: space 8 at the tele end is printed 5.58. With 1.58 the four variable spaces
  have the same sum at all positions (37.9), the focal length is 42.23 (printed 42.28) and the image
  stays at one place. With 5.58 the focal length is 40.50.
- The heading prints 44.28 for the longest focal length, the table 42.28. The lens gives 42.23.
- The table was read by an AI from the text of the patent and traced before it was taken.
