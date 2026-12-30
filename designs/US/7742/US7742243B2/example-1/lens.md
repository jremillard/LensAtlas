# Projection lens, eight elements, two groups

- lens: US7742243B2/example-1
- source: US7742243B2
- example: Example 1, tables 1 and 2 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.58
- f_number: 2.45
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a small projector with a polarizing prism: a negative and a positive group. By
Hon Hai Precision Industry Co., Ltd., from the patent "Projection lens with high resolution and
reduced overall length".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.088 | 1.5 | 1.589 / 61.135 | element 1 |
| 2 | 23.041 | 2.111 | air |  |
| 3 | 66.179 | 4.045 | 1.6073 / 26.65 | element 2, asphere |
| 4 | -39.229 | 2.771 | air | asphere |
| 5 | -79.672 | 1.5 | 1.571 / 50.8 | element 3 |
| 6 | 13.178 | 3.771 | air |  |
| 7 | -35.77 | 3.156 | 1.744 / 44.786 | element 4 |
| 8 | -24.669 | 5.28 | air |  |
| 9 | 43.254 | 3.481 | 1.589 / 61.135 | element 5 |
| 10 | -19.618 | 0.15 | air |  |
| 11 | infinity | 9.834 | air | stop |
| 12 | -25.202 | 1.5 | 1.8467 / 23.78 | element 6 |
| 13 | 32.223 | 3.46 | air |  |
| 14 | -49.8 | 7.1 | 1.5247 / 56.26 | element 7, asphere |
| 15 | -16.129 | 0.246 | air | asphere |
| 16 | 72.513 | 7.946 | 1.6968 / 55.53 | element 8 |
| 17 | -29.765 | 2.15 | air |  |
| 18 | infinity | 22 | 1.6477 / 33.848 | plane plate |
| 19 | infinity | 2 | air |  |
| 20 | infinity | 0.7 | 1.5184 / 61.7 | plane plate |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.7 | 1.523 / 58.57 | plane plate |
| 23 | infinity | 8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -10.97392 | 1.82963E-05 | -9.26848E-08 | 5.59189E-10 | -1.98742E-12 |
| 4 | -22.43766 | 3.49E-06 | 2.72E-08 | 7.02E-11 | -7.8E-13 |
| 14 | -79.16789 | -1.08162E-04 | 9E-07 | -9.89E-09 | 3.47E-11 |
| 15 | 0.4065924 | 1.07E-05 | 8.96E-09 | 2.79E-10 | -2.67E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 21.58 | mm | 0.065 | printed | Example 1, tables 1 and 2 in text.md |
| image | distance of the image from the last surface | object at infinity | 8 | mm | 0.3 | printed | Example 1, tables 1 and 2 in text.md |
| f1 | focal length of surfaces 1 to 8 |  | -38.85 | mm | 0.15 | printed | Example 1, tables 1 and 2 in text.md |
| f2 | focal length of surfaces 9 to 17 |  | 30.425 | mm | 0.05 | printed | Example 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For a far screen the image lies 0.2 mm in front of the printed place, which fits a screen about 2
  m away. The patent does not tell the distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
