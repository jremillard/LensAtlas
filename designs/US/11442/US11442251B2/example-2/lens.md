# Wide-angle lens, 6 elements, 4.02 mm

- lens: US11442251B2/example-2
- source: US11442251B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.02
- f_number: not given
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly
and imaging device". It has 6 elements and 6 aspheric surfaces. The focal length is 4.02 mm, with a
half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.6418 | 0.636 | 1.586 / 61.124 | element 1, asphere |
| 2 | 4.0791 | 2.1941 | air | asphere |
| 3 | -6.412 | 4.9752 | 1.586 / 61.124 | element 2, asphere |
| 4 | -5.2043 | -0.9589 | air | asphere |
| 5 | infinity | 1.0388 | air | stop |
| 6 | 12.5915 | 4.6803 | 1.497 / 81.595 | element 3 |
| 7 | -12.591 | 2.5505 | air |  |
| 8 | 9.4985 | 1.2055 | 1.923 / 18.895 | element 4 |
| 9 | 4.9207 | 4.4279 | 1.497 / 81.595 | element 5 |
| 10 | -8.849 | 0.6054 | air |  |
| 11 | 28.3542 | 2.7417 | 1.586 / 61.124 | element 6, asphere |
| 12 | 25.8789 | 0.2397 | air | asphere |
| 13 | infinity | 0.55 | 1.517 / 64.212 |  |
| 14 | infinity | 0.2397 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.212 |  |
| 16 | infinity | 1.0291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -94.1537 | -4.3543E-03 | 7.3847E-04 | -6.3839E-05 | 3.1021E-06 | -6.3632E-08 |
| 2 | -4.0044 | 3.1143E-03 | -4.5045E-04 | 2.4379E-04 | -3.7692E-05 | 2.4259E-06 |
| 3 | -1.5832 | -4.2953E-03 | -6.6743E-05 | -3.7501E-05 | 6.3967E-06 | -5.2183E-07 |
| 4 | 0.2833 | 2.4162E-04 | 2.4097E-05 | -1.184E-06 | 1.9074E-07 | -4.0434E-09 |
| 11 | 44.4138 | -1.6085E-03 | -8.8171E-05 | 2.4434E-06 | -2.761E-07 | 1.3881E-09 |
| 12 | 66.7133 | -2.3145E-03 | -2.8587E-04 | 1.0778E-05 | 1.5796E-07 | -1.3515E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.02 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space in front of the stop is negative, as in all three examples: the stop stands inside the
  edge of element 2. Image height in the patent: 6.89.
