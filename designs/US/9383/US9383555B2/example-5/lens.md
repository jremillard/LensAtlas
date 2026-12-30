# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-5
- source: US9383555B2
- example: Example 5, in text.md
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
| 1 | -16.3949 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.2572 | 1.68493 | air |  |
| 3 | 8.3055 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.7302 | 0.00002 | air |  |
| 5 | infinity | 0.68002 | air | stop |
| 6 | -4.4415 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 9.1118 | 0.15 | air | asphere |
| 8 | 3.9439 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -4.0317 | 0.2 | air |  |
| 10 | -10000 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -12.4755 | 0.50037 | air | asphere |
| 12 | -8.8343 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.36647 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 6.1685644E-03 | 3.7629714E-04 | 1.3294315E-04 | -6.6272661E-04 | -1.0153078E-04 | 2.5123572E-05 | 1.6046661E-06 | 7.000673E-06 |
| 7 | -1 | 1.490289E-03 | 2.0516194E-05 | -2.8366138E-03 | 5.3871721E-04 | 6.1670732E-04 | -4.1231674E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -2.5747681E-03 | -5.1166286E-03 | 3.9464087E-04 | -1.2102856E-04 | -4.4050934E-05 | 7.5969523E-06 | -1.1478378E-05 | -1.6073373E-05 |
| 10 | -1 | -4.1549964E-05 | 4.4397957E-03 | 2.1703092E-04 | -2.2253916E-04 | -3.0924771E-05 | 1.2146325E-04 | 0 | 0 |
| 11 | -1 | -6.9812796E-03 | 9.6093236E-03 | 1.2503105E-03 | -2.0045277E-03 | -8.5740078E-04 | 3.6539968E-04 | 0 | 0 |
| 12 | -1 | -1.7871411E-02 | 1.4075293E-02 | -4.6420608E-03 | -1.5497149E-03 | -2.6000809E-04 | 9.5510122E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
