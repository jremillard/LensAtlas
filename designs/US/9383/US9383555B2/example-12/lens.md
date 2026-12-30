# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-12
- source: US9383555B2
- example: Example 12, in text.md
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
| 1 | -17.2921 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.3261 | 1.87115 | air |  |
| 3 | 8.958 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.9249 | 0.00002 | air |  |
| 5 | infinity | 0.70002 | air | stop |
| 6 | -4.7009 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 7.2258 | 0.15 | air | asphere |
| 8 | 4.0101 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -3.8689 | 0.2 | air |  |
| 10 | -50 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -10.1234 | 0.6 | air | asphere |
| 12 | -10.7065 | 0.85001 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 2.6 | air |  |
| 14 | infinity | 1.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.43949 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 6.5812237E-03 | -1.2189329E-03 | 4.8783295E-04 | -7.8831726E-04 | -1.3515414E-04 | 4.6788496E-05 | 1.1343604E-05 | 4.3658914E-06 |
| 7 | -1 | 2.7020159E-03 | -1.7092048E-03 | -3.0943202E-03 | 6.5072984E-04 | 2.7561256E-04 | -2.3633081E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -1.458824E-03 | -6.5566297E-03 | 4.1175512E-04 | -2.4602348E-04 | -6.7446332E-05 | 2.637446E-05 | 5.1266328E-06 | -1.2959822E-05 |
| 10 | -1 | 8.2650209E-04 | 3.7142052E-03 | 3.174736E-05 | -2.715652E-04 | -6.0626667E-05 | 9.059594E-05 | 0 | 0 |
| 11 | -1 | -4.9063869E-03 | 8.7327237E-03 | 1.3131993E-03 | -2.0782929E-03 | -8.5642581E-04 | 3.9971646E-04 | 0 | 0 |
| 12 | -1 | -1.7451774E-02 | 1.6748156E-02 | -5.2063245E-03 | -1.5297494E-03 | -1.6125211E-04 | 1.89354E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
