# Projection lens, 11 elements, 7.89 mm

- lens: US7505209B2/table-9
- source: US7505209B2
- example: tables 9 and 10, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.89
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with a very short focal length by Young Optics Inc. from the patent "Fixed-focus
lens", for the back of rear projection television sets. It has 11 elements. Light is traced from the
screen to the light valve. The focal length is 7.89 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.98326099 | 5.81426 | 1.49 / 57.4 | element 1, asphere |
| 2 | 23.9547 | 12.7476 | air | asphere |
| 3 | 46.256 | 2.4504 | 1.81 / 25.5 | element 2 |
| 4 | 18.7413 | 14.4093 | air |  |
| 5 | -37.7267 | 2.4203 | 1.59 / 61.3 | element 3 |
| 6 | 23.7231 | 10.9481 | 1.62 / 36.3 | element 4 |
| 7 | -133.1573 | 57.0101 | air |  |
| 8 | 52.1309 | 7.1712 | 1.67 / 32.2 | element 5 |
| 9 | -40.8464 | 2.7971 | 1.85 / 23.8 | element 6 |
| 10 | -130.1547 | 43.844 | air |  |
| 11 | -199.1652 | 8.7867 | 1.49 / 70.4 | element 7 |
| 12 | -14.2711 | 1.3262 | 1.81 / 40.7 | element 8 |
| 13 | -66.7175 | 3.0105 | air |  |
| 14 | 57.085 | 9.5318 | 1.49 / 70.4 | element 9 |
| 15 | -29.9222 | 0.385 | air |  |
| 16 | 35.5914 | 1.6676 | 1.84 / 43 | element 10 |
| 17 | 17.2416 | 11.0361 | 1.5 / 81.6 | element 11 |
| 18 | -60.7403 | 7.7594 | air |  |
| 19 | infinity | 18 | 1.52 / 64.2 | prism |
| 20 | infinity | 4 | air |  |
| 21 | infinity | 3 | 1.49 / 70.4 | cover glass |
| 22 | infinity | 0.483 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.9721 | 9.19345E-06 | -1.0524E-08 | 6.64938E-12 | -1.65662E-15 |
| 2 | -3.12148 | 3.42407E-05 | -3.219E-08 | 6.0885E-12 | 6.60979E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.89 | mm | 0.126 | printed | lens table of tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. They are kept, so the focal length 7.779 mm and
  the focus are off by a little. With the usual indices of these glasses (1.51680 for 1.52 / 64.2,
  1.84666 for 1.85 / 23.8 and so on) the focal length is 7.888 mm and the light is sharp 0.416 mm
  behind the cover glass, where the patent has 0.483 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
