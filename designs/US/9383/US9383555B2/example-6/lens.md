# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-6
- source: US9383555B2
- example: Example 6, in text.md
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
| 1 | -16.4518 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.2368 | 1.72555 | air |  |
| 3 | 8.1572 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.7689 | 0.00002 | air |  |
| 5 | infinity | 0.68002 | air | stop |
| 6 | -4.8649 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 7.0313 | 0.15 | air | asphere |
| 8 | 3.7415 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -4.0068 | 0.2 | air |  |
| 10 | -10000 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -13.4756 | 0.50037 | air | asphere |
| 12 | -9.1347 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 2.9 | air |  |
| 14 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.41914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 5.5874231E-03 | -1.0065671E-03 | 1.9671317E-04 | -6.4928315E-04 | -9.2704708E-05 | 3.3852922E-05 | 3.4408043E-06 | 5.7233182E-06 |
| 7 | -1 | 1.3188541E-04 | -1.3372053E-03 | -2.9735562E-03 | 5.542293E-04 | 5.4786705E-04 | -3.7836793E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -3.2542152E-03 | -4.5873432E-03 | 2.310491E-04 | -2.3219224E-04 | -6.7353535E-05 | 8.4539828E-06 | -9.3218888E-06 | -1.546293E-05 |
| 10 | -1 | 5.6261784E-04 | 4.2230406E-03 | 2.2290216E-04 | -2.1074218E-04 | -2.9656625E-05 | 1.1965457E-04 | 0 | 0 |
| 11 | -1 | -4.5301926E-03 | 9.2119493E-03 | 1.1385821E-03 | -2.0813184E-03 | -8.6447582E-04 | 3.7903492E-04 | 0 | 0 |
| 12 | -1 | -1.6428603E-02 | 1.4388018E-02 | -5.0293255E-03 | -1.5891795E-03 | -2.4484457E-04 | 1.1064799E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
