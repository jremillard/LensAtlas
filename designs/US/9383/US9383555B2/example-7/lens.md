# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-7
- source: US9383555B2
- example: Example 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.63 mm.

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
| 1 | -16.7519 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.1819 | 1.77402 | air |  |
| 3 | 8.7837 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.5932 | 0.00002 | air |  |
| 5 | infinity | 0.70002 | air | stop |
| 6 | -4.707 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 6.9201 | 0.15 | air | asphere |
| 8 | 3.8976 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -3.8758 | 0.2 | air |  |
| 10 | -100 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -13.3441 | 0.6 | air | asphere |
| 12 | -10.8851 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.39597 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 7.3486246E-03 | -1.2947795E-03 | 3.897435E-04 | -8.0838337E-04 | -1.4103994E-04 | 4.1209943E-05 | 1.1850244E-05 | 5.2541751E-06 |
| 7 | -1 | 3.9133637E-03 | -1.2647512E-03 | -2.9540091E-03 | 6.8598801E-04 | 3.4314811E-04 | -3.2364128E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -3.8997767E-04 | -6.3371585E-03 | 4.6621084E-04 | -2.0095408E-04 | -5.3512078E-05 | 2.1737292E-05 | -2.3466717E-06 | -1.9445456E-05 |
| 10 | -1 | 1.4355894E-03 | 4.0679846E-03 | 2.4556746E-04 | -1.8644191E-04 | -5.409189E-05 | 7.2523622E-05 | 0 | 0 |
| 11 | -1 | -3.9758761E-03 | 8.7522017E-03 | 1.1477768E-03 | -2.1753757E-03 | -9.1311243E-04 | 3.6284502E-04 | 0 | 0 |
| 12 | -1 | -1.7107323E-02 | 1.5834935E-02 | -5.5191782E-03 | -1.6540216E-03 | -2.374474E-04 | 1.2690602E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
