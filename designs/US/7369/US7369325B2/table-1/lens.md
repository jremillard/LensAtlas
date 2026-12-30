# Zoom lens, 11 elements, 6.78 to 64 mm, f/2.8 to 4.8

- lens: US7369325B2/table-1
- source: US7369325B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.78 to 64
- f_number: 2.8 to 4.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens system". It has 11
elements and 2 aspheric surfaces. The focal length is 6.78 to 64 mm at f/2.8 to 4.8. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.78 | 2.8 | not given | 1.3689 | 20.74526 | 6.56962 | 3.1 | 1.073506 |
| 2 | 32 | not given | not given | 25.19752 | 5.2868 | 10.33615 | 6.59899 | 1.073622 |
| 3 | 64 | 4.8 | not given | 29.72851 | 0.82362 | 21.76115 | 2.39239 | 1.073743 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.3765 | 1.2 | 2.00069 / 25.46 | element 1 |
| 2 | 51.9182 | 3.6 | 1.49782 / 82.56 | element 2 |
| 3 | -76.568 | 0.1 | air |  |
| 4 | 35.0375 | 2.5 | 1.795 / 45.3 | element 3 |
| 5 | 109.5761 | d5 | air |  |
| 6 | -176.8587 | 1 | 1.76684 / 46.83 | element 4 |
| 7 | 6.7898 | 2.5 | air | asphere |
| 8 | -21.5979 | 1 | 1.816 / 46.63 | element 5 |
| 9 | 55.7776 | 0.3 | air |  |
| 10 | 16.1058 | 2 | 1.808095 / 22.76 | element 6 |
| 11 | -92.6325 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 12.3441 | 2.1 | 1.58313 / 59.56 | element 7, asphere |
| 14 | -27.6923 | 0.1 | air |  |
| 15 | 5.7682 | 2.8 | 1.49782 / 82.56 | element 8 |
| 16 | 33.7455 | 1 | 1.85026 / 32.35 | element 9 |
| 17 | 4.9538 | 1.1 | air |  |
| 18 | 111.7796 | 1.7 | 1.49782 / 82.56 | element 10 |
| 19 | -19.4238 | d19 | air |  |
| 20 | 11.9959 | 1.7 | 1.49782 / 82.56 | element 11 |
| 21 | 37.1807 | d21 | air |  |
| 22 | infinity | 1.65 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 7 | -0.1663 | 9.2905E-07 | -4.8374E-08 |
| 13 | -1.919 | -3.9289E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.78 | mm | 0.0271 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 32 | mm | 0.128 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
