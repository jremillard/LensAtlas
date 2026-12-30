# Zoom lens, 4 elements, 3.75 to 10.99 mm, f/2.85 to 5.65

- lens: US6081389A/example-3
- source: US6081389A
- example: Numerical example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75 to 10.99
- f_number: 2.85 to 5.65
- half_field_deg: 33.15 to 12.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 4
elements with 3 aspheric surfaces. The focal length is 3.75 to 10.99 mm at f/2.85 to 5.65, with a
half field of 33.15 to 12.55 degrees. The table gives 3 positions.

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
| 1 | 3.75 | 2.85 | 33.15 | 7.64 | 1.77 | 4.46 |
| 2 | 5.49 | not given | not given | 4.78 | 1.07 | 6.03 |
| 3 | 10.99 | 5.65 | 12.55 | 1 | 1 | 11.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.926 | 0.81 | 1.801 / 35 |  |
| 2 | 2.711 | 1.29 | air | diffractive, asphere |
| 3 | 5.176 | 1.91 | 1.84666 / 23.8 |  |
| 4 | 11.618 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 3.679 | 2.34 | 1.72 / 50.3 | diffractive, asphere |
| 7 | -11.286 | 0.1 | air |  |
| 8 | -30 | 1.44 | 1.84666 / 23.8 |  |
| 9 | 6.991 | d9 | air | asphere |
| 10 | infinity | 3.1 | 1.51633 / 64.2 | glass block |
| 11 | infinity | 0.13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.49383 | -6.6018E-04 | -1.0738E-04 | -2.8989E-06 | 0 |
| 6 | -0.034036 | -2.4248E-04 | -1.5612E-04 | 6.5752E-06 | 0 |
| 9 | -7.30229 | 1.06598E-02 | 8.81474E-04 | 9.58382E-06 | 3.62469E-05 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | 1.4835E-03 | -2.1008E-05 | 1.0714E-04 | -1.3771E-05 | 3.4451E-07 |
| 6 | -1.6827E-03 | 2.1443E-04 | -1.2808E-04 | 2.6492E-05 | -1.6646E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | lens table of numerical example 3 in text.md |
| f_2 | focal length | position 2 | 5.49 | mm | 0.022 | printed | lens table of numerical example 3 in text.md |
| f_3 | focal length | position 3 | 10.99 | mm | 0.044 | printed | lens table of numerical example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the F-number and the field of the two ends.
- The phase terms of the two diffractive surfaces stand in one garbled line of the text. They were
  sorted by hand: surface 2 has C1 = +1.4835E-03, surface 6 has C1 = -1.6827E-03. With them the
  focal lengths are right and the picture is sharp at all positions.
- The last space is the printed one (0.13).
- The table was read by an AI from the text of the patent and traced before it was taken.
