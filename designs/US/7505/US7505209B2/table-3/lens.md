# Projection lens, 8 elements, 5.19 mm

- lens: US7505209B2/table-3
- source: US7505209B2
- example: tables 3 and 4, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with a very short focal length by Young Optics Inc. from the patent "Fixed-focus
lens", for the back of rear projection television sets. It has 8 elements. Light is traced from the
screen to the light valve. The focal length is 5.19 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205 | 4 | 1.52 / 52.1 | element 1, asphere |
| 2 | 41.5317 | 9.8028 | air | asphere |
| 3 | 58.3836 | 3.5 | 1.62 / 58.1 | element 2 |
| 4 | 18.2744 | 10.4571 | air |  |
| 5 | 357.475 | 2.4 | 1.49 / 70.4 | element 3 |
| 6 | 18.9214 | 61.3242 | air |  |
| 7 | 38.2723 | 5.1 | 1.81 / 33.3 | element 4 |
| 8 | -525.5819 | 23.7571 | air |  |
| 9 | 24.5743 | 4 | 1.49 / 70.4 | element 5 |
| 10 | -39.3351 | 0.9763 | air |  |
| 11 | -22.2536 | 2 | 1.85 / 23.8 | element 6 |
| 12 | 15.2251 | 6.5 | 1.5 / 81.6 | element 7 |
| 13 | -25.7044 | 3.8957 | air |  |
| 14 | 30.9257 | 6 | 1.67 / 32.2 | element 8 |
| 15 | -30.8029 | 3.0437 | air |  |
| 16 | infinity | 10 | 1.52 / 64.2 | prism |
| 17 | infinity | 4.5 | air |  |
| 18 | infinity | 3 | 1.49 / 70.4 | cover glass |
| 19 | infinity | 0.48 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 10.07125 | 1.42203E-05 | -1.1215E-08 | 8.27069E-12 | -3.05092E-15 |
| 2 | -3.37495 | 1.25851E-05 | 9.03585E-09 | -3.32153E-11 | 1.65379E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.083 | printed | lens table of tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. They are kept, so the focal length 5.218 mm and
  the focus are off by a little. With the usual indices of these glasses (1.51680 for 1.52 / 64.2,
  1.84666 for 1.85 / 23.8 and so on) the focal length is 5.193 mm and the light is sharp 0.488 mm
  behind the cover glass, where the patent has 0.48 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
