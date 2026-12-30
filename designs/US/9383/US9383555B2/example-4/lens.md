# Camera lens, 6 elements, 4.68 mm

- lens: US9383555B2/example-4
- source: US9383555B2
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.68
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.68 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.0307 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.1268 | 1.51747 | air |  |
| 3 | 7.7961 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.4769 | 0.00002 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -4.2659 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 9.0109 | 0.15 | air | asphere |
| 8 | 4.0102 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -3.9299 | 0.2 | air |  |
| 10 | -10000 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -16.0005 | 0.50036 | air | asphere |
| 12 | -10.5053 | 0.70002 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 2.3 | air |  |
| 14 | infinity | 1.2 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.64647 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 7.4926052E-03 | 1.1460193E-03 | -1.861995E-04 | -6.0312019E-04 | -8.7046884E-05 | 1.1334053E-05 | -2.5468386E-06 | 8.7823398E-06 |
| 7 | -1 | 1.1227733E-02 | 6.7701809E-04 | -2.935814E-03 | 1.7148372E-04 | 6.9277888E-04 | -4.224853E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | 7.1260395E-03 | -5.0416075E-03 | -2.8899716E-05 | -1.3726197E-04 | -4.8767895E-05 | 1.6086385E-06 | -1.4210755E-05 | -1.5652353E-05 |
| 10 | -1 | 1.2950331E-03 | 2.4505233E-03 | 4.5322149E-05 | -2.2864912E-04 | -1.385969E-06 | 1.4225855E-04 | 0 | 0 |
| 11 | -1 | -8.8321408E-03 | 9.0509371E-03 | 7.2509657E-04 | -2.0201209E-03 | -8.2840469E-04 | 3.6787139E-04 | 0 | 0 |
| 12 | -1 | -2.0761457E-02 | 1.3916614E-02 | -4.1334881E-03 | -1.6031457E-03 | -3.0480417E-04 | 6.3900004E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.68 | mm | 0.0187 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
