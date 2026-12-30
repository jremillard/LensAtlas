# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-14
- source: US9383555B2
- example: Example 14, in text.md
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
| 1 | -16.4294 | 1.00005 | 1.6228 / 57.1 | element 1 |
| 2 | 3.0668 | 1.73473 | air |  |
| 3 | 6.3805 | 3.7 | 1.755 / 52.3 | element 2 |
| 4 | -5.6095 | 0.00002 | air |  |
| 5 | infinity | 0.70002 | air | stop |
| 6 | -10.3583 | 0.7 | 1.6518 / 21 | element 3, asphere |
| 7 | 8.7374 | 0.15 | air | asphere |
| 8 | 4.2311 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -5.2195 | 0.2 | air |  |
| 10 | -50 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -22.1857 | 0.6 | air | asphere |
| 12 | -9.9921 | 0.70002 | 1.6518 / 21 | element 6, asphere |
| 13 | infinity | 2.6 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.05292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.1807208E-03 | -2.2664654E-03 | 5.8505295E-04 | -6.8157326E-04 | -1.0460876E-04 | 5.4869859E-05 | 4.185572E-07 | -6.800254E-07 |
| 7 | -1 | -1.6710377E-03 | -2.4163653E-03 | -3.211598E-03 | 6.0945995E-04 | 2.6274261E-04 | -1.633107E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | 4.3131541E-04 | -6.3534613E-03 | 5.2154368E-04 | -1.854254E-04 | -3.0253078E-05 | 5.7547534E-05 | 1.7405484E-05 | -9.3018294E-06 |
| 10 | -1 | 1.1404314E-03 | 4.2902452E-03 | 1.9214242E-04 | -2.2733727E-04 | -8.471312E-05 | 3.6190757E-05 | 0 | 0 |
| 11 | -1 | -3.4548071E-03 | 8.5786281E-03 | 1.1273543E-03 | -2.2078295E-03 | -9.3682461E-04 | 3.5757439E-04 | 0 | 0 |
| 12 | -1 | -1.819355E-02 | 1.555487E-02 | -5.6688848E-03 | -1.649196E-03 | -1.9661625E-04 | 1.7440672E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
