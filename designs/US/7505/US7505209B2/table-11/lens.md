# Projection lens, 11 elements, 7.24 mm

- lens: US7505209B2/table-11
- source: US7505209B2
- example: tables 11 and 12, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.24
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with a very short focal length by Young Optics Inc. from the patent "Fixed-focus
lens", for the back of rear projection television sets. It has 11 elements. Light is traced from the
screen to the light valve. The focal length is 7.24 mm.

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
| 1 | 86.48659869 | 5.1871647 | 1.49 / 57.4 | element 1, asphere |
| 2 | 24.467 | 11.5376 | air | asphere |
| 3 | 40.8693 | 2.6561 | 1.81 / 25.5 | element 2 |
| 4 | 18.3644 | 15.9798 | air |  |
| 5 | -38.7575 | 3.0261 | 1.59 / 61.3 | element 3 |
| 6 | 24.2943 | 10.9957 | 1.62 / 36.3 | element 4 |
| 7 | -205.1236 | 58.5787 | air |  |
| 8 | 50.4026 | 7.4922 | 1.67 / 32.2 | element 5 |
| 9 | -39.691 | 2.2313 | 1.85 / 23.8 | element 6 |
| 10 | -125.8994 | 43.1842 | air |  |
| 11 | -288.8269 | 6.7403 | 1.49 / 70.4 | element 7 |
| 12 | -13.4153 | 1.3607 | 1.81 / 40.7 | element 8 |
| 13 | -66.1658 | 3.0607 | air |  |
| 14 | 52.9875 | 7.5045 | 1.49 / 70.4 | element 9 |
| 15 | -28.1482 | 0.1981 | air |  |
| 16 | 37.7023 | 1.6335 | 1.79 / 43.9 | element 10 |
| 17 | 16.2061 | 9.611 | 1.5 / 81.6 | element 11 |
| 18 | -52.8655 | 6.2521 | air |  |
| 19 | infinity | 18 | 1.52 / 64.2 | prism |
| 20 | infinity | 4 | air |  |
| 21 | infinity | 3 | 1.49 / 70.4 | cover glass |
| 22 | infinity | 0.483 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.0995 | 1.18688E-05 | -1.4248E-08 | 9.47371E-12 | -2.52553E-15 |
| 2 | -3.79352 | 3.94822E-05 | -3.9E-08 | 7.57086E-12 | 1.19914E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.24 | mm | 0.116 | printed | lens table of tables 11 and 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. They are kept, so the focal length 7.137 mm and
  the focus are off by a little. With the usual indices of these glasses (1.51680 for 1.52 / 64.2,
  1.84666 for 1.85 / 23.8 and so on) the focal length is 7.238 mm and the light is sharp 0.446 mm
  behind the cover glass, where the patent has 0.483 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
