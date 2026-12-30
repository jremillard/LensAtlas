# Projection lens, eight elements, two groups

- lens: US7742243B2/example-2
- source: US7742243B2
- example: Example 2, tables 3 and 4 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.57
- f_number: 2.44
- half_field_deg: 28.49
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
- Half field: 28.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.37951 | 1.5 | 1.5163 / 64.142 | element 1 |
| 2 | 19.45174 | 2.784273 | air |  |
| 3 | 67.52031 | 4.063589 | 1.6073 / 26.65 | element 2, asphere |
| 4 | -35.39937 | 1.838138 | air | asphere |
| 5 | -115.634 | 1.5 | 1.5225 / 59.8354 | element 3 |
| 6 | 12.79318 | 4.061006 | air |  |
| 7 | -33.31014 | 3.632139 | 1.6204 / 60.2896 | element 4 |
| 8 | -22.97251 | 5.274921 | air |  |
| 9 | 47.65653 | 3.315928 | 1.589 / 61.135 | element 5 |
| 10 | -19.51972 | 0.15 | air |  |
| 11 | infinity | 8.758488 | air | stop |
| 12 | -24.89886 | 1.5 | 1.8467 / 23.78 | element 6 |
| 13 | 30.70857 | 3.418172 | air |  |
| 14 | -50.35514 | 7.1 | 1.5247 / 56.26 | element 7, asphere |
| 15 | -15.63497 | 1.041066 | air | asphere |
| 16 | 84.05907 | 7.926621 | 1.6968 / 55.53 | element 8 |
| 17 | -28.60263 | 2.135659 | air |  |
| 18 | infinity | 22 | 1.6477 / 33.848 | plane plate |
| 19 | infinity | 2 | air |  |
| 20 | infinity | 0.7 | 1.5184 / 61.7 | plane plate |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.7 | 1.523 / 58.57 | plane plate |
| 23 | infinity | 8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -10.17326 | 1.74E-05 | -1.02E-07 | 6.22E-10 | -2.15E-12 |
| 4 | -19.16988 | 1.81E-06 | 3.9E-08 | 3.7E-11 | -6.46E-13 |
| 14 | -91.33926 | -1.21802E-04 | 1.14E-06 | -1.34E-08 | 5.7E-11 |
| 15 | 0.3093345 | 8.74E-06 | -4.76E-09 | 3.04E-10 | -3.85E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 20.57 | mm | 0.062 | printed | Example 2, tables 3 and 4 in text.md |
| image | distance of the image from the last surface | object at infinity | 8 | mm | 0.3 | printed | Example 2, tables 3 and 4 in text.md |
| f1 | focal length of surfaces 1 to 8 |  | -43.378 | mm | 0.15 | printed | Example 2, tables 3 and 4 in text.md |
| f2 | focal length of surfaces 9 to 17 |  | 29.585 | mm | 0.05 | printed | Example 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For a far screen the image lies 0.2 mm in front of the printed place, which fits a screen about 2
  m away. The patent does not tell the distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
