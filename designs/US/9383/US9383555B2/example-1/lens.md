# Camera lens, 6 elements, 4.68 mm

- lens: US9383555B2/example-1
- source: US9383555B2
- example: Example 1, in text.md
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

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.0028 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.1023 | 1.72148 | air |  |
| 3 | 9.5114 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.4913 | 0.00002 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -4.3687 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 11.0194 | 0.15 | air | asphere |
| 8 | 3.7836 | 2.18923 | 1.5339 / 56 | element 4, asphere |
| 9 | -5.161 | 0.2 | air |  |
| 10 | 47.8358 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -11.5322 | 0.50036 | air | asphere |
| 12 | -8.838 | 0.70002 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.41173 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 4.5461595E-03 | -4.6801135E-04 | -5.473311E-04 | -5.9052316E-05 | 8.3853951E-05 | 4.9787435E-05 | -1.5545871E-05 | 3.0333532E-06 |
| 7 | -1 | 1.579311E-03 | -2.2626274E-03 | -3.2644487E-04 | 4.5376646E-04 | 1.1092399E-04 | -6.091965E-05 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -4.9541018E-03 | 3.8630852E-03 | -2.0162564E-04 | -1.4892261E-04 | -1.7330176E-06 | 3.8453547E-05 | 3.7180158E-07 | -3.8938003E-06 |
| 10 | -1 | -3.5018449E-04 | 8.4265693E-04 | -2.7405436E-04 | -3.3738862E-04 | -2.608223E-05 | 1.4375497E-04 | 0 | 0 |
| 11 | -1 | -7.0343776E-03 | 1.696023E-03 | -1.8416642E-05 | -1.6412146E-03 | -5.2906671E-04 | 4.9034938E-04 | 0 | 0 |
| 12 | -1 | -4.51477E-03 | -3.7940482E-03 | -2.5909004E-03 | -5.9928496E-04 | 3.5669815E-05 | 8.5319892E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.68 | mm | 0.0187 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
