# Projection lens, 9 elements, 5.19 mm

- lens: US7505209B2/table-1
- source: US7505209B2
- example: tables 1 and 2, in text.md
- type: projection lens
- elements: 10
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
lens", for the back of rear projection television sets. It has 9 elements. Light is traced from the
screen to the light valve. The focal length is 5.19 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.6608 | 4 | 1.52 / 53 | element 1, asphere |
| 2 | 35.6956 | 9.6716 | air | asphere |
| 3 | 31.5627 | 3.24 | 1.65 / 33.8 | element 2 |
| 4 | 15.7686 | 11.1842 | air |  |
| 5 | -180.6161 | 2.73 | 1.59 / 61.3 | element 3 |
| 6 | 20.6557 | 54.5687 | air |  |
| 7 | 45.8669 | 3.71 | 1.72 / 38 | element 4 |
| 8 | -194.5185 | 31.3991 | air |  |
| 9 | 42.9152 | 5.78 | 1.49 / 70.4 | element 5 |
| 10 | -12.6281 | 1.24 | 1.81 / 33.3 | element 6 |
| 11 | 56.9428 | 1.0481 | air |  |
| 12 | 30.97 | 5.06 | 1.69 / 31.2 | element 7 |
| 13 | -30.97 | 2.1069 | air |  |
| 14 | 23.3646 | 1.21 | 1.76 / 27.5 | element 8 |
| 15 | 11.2029 | 7.56 | 1.5 / 81.6 | element 9 |
| 16 | -41.314 | 4.5 | air |  |
| 17 | infinity | 10 | 1.52 / 64.2 | prism |
| 18 | infinity | 3 | air |  |
| 19 | infinity | 3 | 1.49 / 70.4 | cover glass |
| 20 | infinity | 0.48 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 8.7669 | 2.23926E-05 | -2.4159E-08 | 1.53738E-11 | -4.57973E-15 |
| 2 | -10.0254 | 4.71049E-05 | 4.4933E-08 | -8.23393E-12 | 1.82609E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.083 | printed | lens table of tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. They are kept, so the focal length 5.176 mm and
  the focus are off by a little. With the usual indices of these glasses (1.51680 for 1.52 / 64.2,
  1.84666 for 1.85 / 23.8 and so on) the focal length is 5.192 mm and the light is sharp 0.465 mm
  behind the cover glass, where the patent has 0.48 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
