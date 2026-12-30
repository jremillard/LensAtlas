# Zoom lens, 7 elements, 5.15 to 14.56 mm

- lens: US9069159B2/table-5
- source: US9069159B2
- example: Table 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.56
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Zoom lens". It has 7 elements
and 5 aspheric surfaces. The focal length is 5.15 to 14.56 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 4.07.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | not given | not given | 9.0846 | 3.8525 | 2.6803 |
| 2 | 7.97 | not given | not given | 4.6601 | 7.0199 | 2.4023 |
| 3 | 14.56 | not given | not given | 0.7 | 13.4774 | 2.6767 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.3517 | 0.6 | 1.89 / 41 | element 1 |
| 2 | 5.1152 | 1.8 | air |  |
| 3 | 15.4596 | 1.65 | 1.74 / 28.5 | element 2 |
| 4 | -15.5858 | 0.1 | air |  |
| 5 | -12.5861 | 0.6 | 1.59 / 62 | element 3, asphere |
| 6 | -280.5606 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.3119 | 1.59 | 1.59 / 62 | element 4, asphere |
| 9 | -72.9007 | 0.1 | air | asphere |
| 10 | 8.5454 | 1.682 | 1.89 / 41 | element 5 |
| 11 | -15.3733 | 0.1 | air |  |
| 12 | -43.8698 | 0.991 | 1.83 / 24 | element 6 |
| 13 | 3.8474 | d13 | air | asphere |
| 14 | 60 | 1.6 | 1.59 / 62 | element 7 |
| 15 | -12.8951 | d15 | air | asphere |
| 16 | infinity | 0.72 | 1.51633 / 64.142 |  |
| 17 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | -0.067727194 | 8.93028E-04 | -9.6964E-05 | 2.86381E-05 | -4.29759E-06 | 3.53802E-07 | -1.42766E-08 | 2.18704E-10 |
| 8 | -0.001581346 | -1.142905E-03 | 1.75638E-04 | -9.60038E-05 | 2.55674E-05 | -3.99166E-06 | 2.75482E-07 | 1.78878E-09 |
| 9 | 0 | -3.46092E-05 | -7.11964E-05 | 1.21875E-04 | -6.04308E-05 | 1.28349E-05 | -9.77908E-07 | 0 |
| 13 | 0 | 2.307479E-03 | 3.77905E-04 | -1.54326E-04 | 3.19407E-05 | -7.48753E-07 | -1.78854E-07 | 0 |
| 15 | 0 | 4.08082E-04 | -5.35629E-05 | 3.27124E-06 | -3.99887E-08 | -4.38902E-09 | 1.40744E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 7.97 | mm | 0.0319 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 14.56 | mm | 0.0582 | printed | lens table of Table 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.03 | printed | lens table of Table 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.03 | printed | lens table of Table 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.03 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
- A16 of surfaces 9, 13 and 15 is printed as 0 in Table 6. An earlier version of this file had the
  value of surface 5 there.
