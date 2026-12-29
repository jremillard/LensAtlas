# Zoom lens, 4 elements, 3.75 to 10.95 mm, f/2.85 to 5.67

- lens: US6081389A/example-5
- source: US6081389A
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75 to 10.95
- f_number: 2.85 to 5.67
- half_field_deg: 33.15 to 12.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 4
elements and 3 aspheric surfaces. One surface is diffractive. The focal length is 3.75 to 10.95 mm
at f/2.85 to 5.67, with a half field of 33.15 to 12.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰, the optical path added in mm
  at 587.6 nm, first order. The patent names them C1 to C5. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 3.75 | 2.85 | 33.15 | 7.85 | 2.69 | 1.29 |
| 2 | 6.45 | not given | not given | 3.94 | 0.07 | 3.13 |
| 3 | 10.95 | 5.67 | 12.645 | 0.16 | 0.1 | 6.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.347 | 0.81 | 1.762 / 40.1 | element 1 |
| 2 | 3.564 | 1.86 | air | asphere, diffractive |
| 3 | 7.114 | 1.46 | 1.84666 / 23.8 | element 2 |
| 4 | 16.975 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 3.947 | 2.67 | 1.734 / 51.5 | element 3, asphere |
| 7 | -6.098 | 0.1 | air |  |
| 8 | -7.045 | 2.6 | 1.84666 / 23.8 | element 4 |
| 9 | 11.231 | d9 | air | asphere |
| 10 | infinity | 3.1 | 1.51633 / 64.2 |  |
| 11 | infinity | 1.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.0913 | 1.0042E-03 | 3.2007E-05 | -1.4811E-06 | 0 |
| 6 | -0.18522 | -6.4858E-04 | -1.7487E-05 | -1.256E-05 | 0 |
| 9 | -7.30229 | 7.57468E-03 | 7.85907E-04 | -4.38603E-06 | 4.77683E-06 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -1.6475E-04 | 1.4596E-04 | 1.8352E-05 | 4.9532E-06 | 3.3826E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 6.45 | mm | 0.0258 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 10.95 | mm | 0.0438 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The diffractive surface adds a power of -2 C2 to surface 2, 0.00033 per mm. With it the focal
  lengths are 3.755, 6.444 and 10.947.
