# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-8
- source: US9383555B2
- example: Example 8, in text.md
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
| 1 | -16.6851 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.1877 | 1.79562 | air |  |
| 3 | 8.8582 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.6044 | 0.00002 | air |  |
| 5 | infinity | 0.70002 | air | stop |
| 6 | -4.7799 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 6.9353 | 0.15 | air | asphere |
| 8 | 3.8606 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -3.8664 | 0.2 | air |  |
| 10 | -50 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -12.5956 | 0.6 | air | asphere |
| 12 | -10.8953 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.39636 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 7.3584099E-03 | -1.2022179E-03 | 4.0079151E-04 | -8.230787E-04 | -1.5137045E-04 | 3.795684E-05 | 1.2742579E-05 | 5.8945849E-06 |
| 7 | -1 | 3.9563005E-03 | -1.2729845E-03 | -2.9471907E-03 | 6.82918E-04 | 3.1127315E-04 | -3.1093561E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -2.7538399E-04 | -6.337384E-03 | 4.5755584E-04 | -2.1379193E-04 | -6.0046989E-05 | 2.0460645E-05 | -1.162074E-06 | -1.9212624E-05 |
| 10 | -1 | 1.4926923E-03 | 4.0928341E-03 | 2.5325247E-04 | -1.811849E-04 | -5.2702831E-05 | 7.2273602E-05 | 0 | 0 |
| 11 | -1 | -3.842754E-03 | 8.7714589E-03 | 1.1601513E-03 | -2.1679564E-03 | -9.1043567E-04 | 3.6249149E-04 | 0 | 0 |
| 12 | -1 | -1.7054863E-02 | 1.5814036E-02 | -5.5230468E-03 | -1.6491985E-03 | -2.3465369E-04 | 1.2790563E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
