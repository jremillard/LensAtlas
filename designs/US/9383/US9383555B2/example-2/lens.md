# Camera lens, 6 elements, 4.76 mm

- lens: US9383555B2/example-2
- source: US9383555B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.76 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.0233 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.1453 | 1.64365 | air |  |
| 3 | 9.5311 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.4755 | 0.00002 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -4.221 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 11.045 | 0.15 | air | asphere |
| 8 | 3.759 | 2.3 | 1.5339 / 56 | element 4, asphere |
| 9 | -5.1488 | 0.2 | air |  |
| 10 | 31.8403 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -11.8978 | 0.50036 | air | asphere |
| 12 | -8.5603 | 0.70002 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.37981 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 5.1355246E-03 | -3.5652299E-04 | -5.3536977E-04 | -6.3698863E-05 | 7.9993277E-05 | 4.7861831E-05 | -1.486177E-05 | 3.6095246E-06 |
| 7 | -1 | 1.7092451E-03 | -2.2160942E-03 | -3.2318111E-04 | 4.4896698E-04 | 8.4625108E-05 | -5.2452017E-05 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -5.0899737E-03 | 3.8242317E-03 | -2.0522243E-04 | -1.454431E-04 | 1.7126242E-06 | 4.0645575E-05 | 1.0787694E-06 | -4.2884376E-06 |
| 10 | -1 | -6.1454567E-04 | 7.7540717E-04 | -2.934056E-04 | -3.4211634E-04 | -3.1663199E-05 | 1.3851698E-04 | 0 | 0 |
| 11 | -1 | -7.0108481E-03 | 1.6601079E-03 | -1.7823331E-05 | -1.6380659E-03 | -5.2956386E-04 | 4.8816991E-04 | 0 | 0 |
| 12 | -1 | -4.1825659E-03 | -3.6552371E-03 | -2.5602851E-03 | -5.9012182E-04 | 4.2203515E-05 | 9.1618032E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
