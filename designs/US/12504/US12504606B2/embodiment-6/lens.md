# Camera lens, 4 elements, 30.9 mm

- lens: US12504606B2/embodiment-6
- source: US12504606B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: not given
- half_field_deg: 15
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Lens assembly and electronic
apparatus including the same". It has 4 elements and 5 aspheric surfaces. The focal length is 30.9
mm, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.375 | 2.3 | 1.5348 / 55.71 | element 1, asphere |
| 2 | -18.357 | 0.05 | air | asphere |
| 3 | -27.485 | 1.33 | 1.61444 / 25.94 | element 2 |
| 4 | 5.896 | 1.417 | air | asphere |
| 5 | 6.625 | 2.5 | 1.65037 / 21.52 | element 3, asphere |
| 6 | -8.082 | 0.05 | air |  |
| 7 | -10.356 | 0.7 | 1.63492 / 23.89 | element 4, asphere |
| 8 | 5.965 | 18 | air |  |
| 9 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 10 | infinity | 0.737 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.27965 | 2.185238E-04 | 7.624195E-06 | 5.354501E-07 | -2.68195E-08 | 3.694927E-09 | -3.441012E-10 |
| 2 | 0 | 5.943938E-04 | 3.776041E-06 | -1.241556E-06 | -1.074285E-08 | -1.855852E-09 | 0 |
| 4 | 0 | -1.00475E-04 | -3.231913E-07 | -2.08694E-07 | 4.535841E-07 | 0 | 0 |
| 5 | 0.0679 | -4.206158E-04 | 1.025803E-05 | -1.189531E-05 | 7.857699E-07 | -2.191706E-08 | 0 |
| 7 | -5.33868 | -6.757157E-04 | -7.634305E-06 | 1.267722E-05 | -4.230004E-07 | -6.054531E-08 | 5.249441E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
