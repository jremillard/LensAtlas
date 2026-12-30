# Projection lens, 9 elements, 4.78 mm

- lens: US7505209B2/table-5
- source: US7505209B2
- example: tables 5 and 6, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with a very short focal length by Young Optics Inc. from the patent "Fixed-focus
lens", for the back of rear projection television sets. It has 9 elements. Light is traced from the
screen to the light valve. The focal length is 4.78 mm.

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
| 1 | 30.7719 | 4 | 1.52 / 52.1 | element 1, asphere |
| 2 | 18.5371 | 19.1527 | air | asphere |
| 3 | 134.1675 | 3.5 | 1.59 / 61.3 | element 2 |
| 4 | 18.6371 | 11.0436 | air |  |
| 5 | 920.8331 | 2.4 | 1.49 / 70.4 | element 3 |
| 6 | 21.1916 | 54.4844 | air |  |
| 7 | 60.8982 | 5.1 | 1.81 / 40.7 | element 4 |
| 8 | -150.7991 | 39.739 | air |  |
| 9 | 24.2223 | 6.5 | 1.5 / 81.6 | element 5 |
| 10 | -15.0487 | 2 | 1.81 / 33.3 | element 6 |
| 11 | 26.8 | 0.8112 | air |  |
| 12 | 37.5919 | 4 | 1.49 / 70.4 | element 7 |
| 13 | -23.3023 | 2.2391 | air |  |
| 14 | 29.9807 | 4 | 1.49 / 70.4 | element 8 |
| 15 | -46.0619 | 0.1625 | air |  |
| 16 | -140.5719 | 3 | 1.85 / 23.8 | element 9 |
| 17 | -47.5584 | 3.0465 | air |  |
| 18 | infinity | 10 | 1.52 / 64.2 | prism |
| 19 | infinity | 4.5 | air |  |
| 20 | infinity | 3 | 1.49 / 70.4 | cover glass |
| 21 | infinity | 0.48 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.3432 | -3.6052E-06 | 1.27354E-08 | -9.46646E-12 | 3.30199E-15 |
| 2 | -1.43872 | -1.33545E-05 | 2.88678E-08 | -2.30015E-11 | 5.53763E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.076 | printed | lens table of tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only. They are kept, so the focal length 4.767 mm and
  the focus are off by a little. With the usual indices of these glasses (1.51680 for 1.52 / 64.2,
  1.84666 for 1.85 / 23.8 and so on) the focal length is 4.781 mm and the light is sharp 0.533 mm
  behind the cover glass, where the patent has 0.48 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
