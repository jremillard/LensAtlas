# Camera lens, 6 elements, 4.46 mm

- lens: US9383555B2/example-15
- source: US9383555B2
- example: Example 15, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.46
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.46 mm.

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
| 1 | -40.0278 | 1.00005 | 1.755 / 52.3 | element 1 |
| 2 | 3.3804 | 1.49671 | air |  |
| 3 | 8.2877 | 3.7 | 1.8348 / 42.7 | element 2 |
| 4 | -5.4766 | 0.00002 | air |  |
| 5 | infinity | 0.70002 | air | stop |
| 6 | -5.6053 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 7.3258 | 0.15 | air | asphere |
| 8 | 3.8947 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -4.1784 | 0.2 | air |  |
| 10 | -50 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -12.0111 | 0.6 | air | asphere |
| 12 | -13.6641 | 0.70002 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.35443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 3.8444001E-03 | -1.6880696E-03 | 4.9899074E-04 | -7.9641989E-04 | -1.5393923E-04 | 4.6680872E-05 | 4.2993358E-06 | 7.4751279E-06 |
| 7 | -1 | 1.7341693E-03 | -1.678171E-03 | -3.0495442E-03 | 6.4564541E-04 | 2.6349095E-04 | -1.7523183E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | 1.9672471E-03 | -6.0058823E-03 | 6.4641903E-04 | -1.6514924E-04 | -3.5178468E-05 | 5.1998701E-05 | 1.3371904E-05 | -1.0188984E-05 |
| 10 | -1 | 1.6253022E-03 | 3.747014E-03 | 1.039951E-04 | -2.3240832E-04 | -7.5074868E-05 | 3.8040097E-05 | 0 | 0 |
| 11 | -1 | -3.1467182E-03 | 8.8404977E-03 | 1.185722E-03 | -2.1783468E-03 | -9.1765037E-04 | 3.6108998E-04 | 0 | 0 |
| 12 | -1 | -1.6224325E-02 | 1.587347E-02 | -5.5682903E-03 | -1.6239146E-03 | -1.9936153E-04 | 1.615191E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.46 | mm | 0.0178 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
