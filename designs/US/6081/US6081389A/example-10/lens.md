# Zoom lens, 11 elements, 47.63 to 76.42 mm, f/2.57 to 3.6

- lens: US6081389A/example-10
- source: US6081389A
- example: Numerical example 10, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 47.63 to 76.42
- f_number: 2.57 to 3.6
- half_field_deg: 24.3 to 15.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 11
elements with 1 aspheric surface. The focal length is 47.63 to 76.42 mm at f/2.57 to 3.6, with a
half field of 24.3 to 15.75 degrees. The table gives 3 positions.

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
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d20 | d24 |
|---|---|---|---|---|---|---|
| 1 | 47.63 | 2.57 | 24.3 | 16.84 | 34 | 10.67677 |
| 2 | 63.13 | not given | not given | 6.56 | 61.78 | 10.43103 |
| 3 | 76.42 | 3.6 | 15.75 | 1.07 | 85.6 | 10.18058 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.51633 / 64.1 | glass plate |
| 2 | infinity | 0.1 | air |  |
| 3 | 72.395 | 3.7 | 1.49171 / 57.4 | diffractive, asphere |
| 4 | 28.232 | 23.64 | air |  |
| 5 | -23.044 | 1.6 | 1.58144 / 40.8 |  |
| 6 | 95.349 | 4.2 | 1.80518 / 25.4 |  |
| 7 | -67.524 | d7 | air |  |
| 8 | infinity | 3.7 | 1.65844 / 50.9 | stop |
| 9 | -78.004 | 0.2 | air |  |
| 10 | 52.215 | 5 | 1.51633 / 64.1 |  |
| 11 | -180.896 | 9.46 | air |  |
| 12 | -68.004 | 2 | 1.74077 / 27.8 |  |
| 13 | -191.961 | 18.04 | air |  |
| 14 | 343.204 | 2 | 1.62588 / 35.7 |  |
| 15 | 54.449 | 2.53 | air |  |
| 16 | 235.377 | 2 | 1.84666 / 23.8 |  |
| 17 | 70.224 | 7.4 | 1.51633 / 64.1 |  |
| 18 | -70.224 | 0.3 | air |  |
| 19 | 74.728 | 5.1 | 1.65844 / 50.9 |  |
| 20 | -588.246 | d20 | air |  |
| 21 | 238.154 | 4 | 1.63854 / 55.4 |  |
| 22 | -238.154 | 9.98 | air |  |
| 23 | infinity | 40 | 1.51633 / 64.1 | glass block |
| 24 | infinity | d24 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 3.98722 | 3.57909E-06 | 4.66608E-09 | -1.54183E-11 | 3.68607E-14 | -1.98234E-17 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 3 | -3.63257E-07 | 1.08111E-07 | -1.8134E-10 | -3.614044E-13 | -9.41578E-18 | 3.42317E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 47.63 | mm | 0.191 | printed | lens table of numerical example 10 in text.md |
| f_2 | focal length | position 2 | 63.13 | mm | 0.253 | printed | lens table of numerical example 10 in text.md |
| f_3 | focal length | position 3 | 76.42 | mm | 0.306 | printed | lens table of numerical example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle F-number is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
