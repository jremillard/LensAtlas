# Projection lens, 8 elements, 5.415 mm

- lens: US7505209B2/table-7
- source: US7505209B2
- example: tables 7 and 8, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.415
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with a very short focal length by Young Optics Inc. from the patent "Fixed-focus
lens", for the back of rear projection television sets. It has 8 elements. Light is traced from the
screen to the light valve. The focal length is 5.415 mm.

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
| 1 | 105.9039 | 5.937 | 1.49 / 57.4 | element 1, asphere |
| 2 | 21.5083 | 22.0921 | air | asphere |
| 3 | -80.9394 | 2.6187 | 1.74 / 49.2 | element 2 |
| 4 | 21.0825 | 34.5463 | air |  |
| 5 | -87.7244 | 6.1521 | 1.7 / 30.1 | element 3 |
| 6 | -47.5152 | 49.0131 | air |  |
| 7 | 34.1179 | 5.2598 | 1.66 / 50.9 | element 4 |
| 8 | 254.6714 | 32.0888 | air |  |
| 9 | 31.7858 | 4.6021 | 1.49 / 70.4 | element 5 |
| 10 | -13.6281 | 0.987 | 1.81 / 25.5 | element 6 |
| 11 | 82.0294 | 1.4804 | air |  |
| 12 | 51.702 | 6.9337 | 1.49 / 70.4 | element 7 |
| 13 | -27.0639 | 3.8462 | air |  |
| 14 | 96.4744 | 2.9936 | 1.85 / 23.8 | element 8 |
| 15 | -56.5568 | 4.4981 | air |  |
| 16 | infinity | 10 | 1.52 / 64.2 | prism |
| 17 | infinity | 3 | air |  |
| 18 | infinity | 3 | 1.49 / 70.4 | cover glass |
| 19 | infinity | 0.48 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 8.8482 | 8.54953E-06 | -8.3976E-09 | 4.93371E-12 | -9.50487E-16 |
| 2 | -3.17949 | 3.86429E-05 | -2.9174E-08 | 1.82533E-11 | -1.17903E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.415 | mm | 0.087 | printed | lens table of tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space 17 between prism and cover glass is printed as 4.5 mm. With it the light is sharp 1.48
  mm in front of the printed place. With 3.0 mm, the value of table 1, it is sharp at the printed
  place, so 3.0 mm is used here.
- The indices are printed with two decimals only. They are kept, so the focal length 5.439 mm and
  the focus are off by a little. With the usual indices of these glasses (1.51680 for 1.52 / 64.2,
  1.84666 for 1.85 / 23.8 and so on) the focal length is 5.421 mm and the light is sharp 0.5 mm
  behind the cover glass, where the patent has 0.48 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
