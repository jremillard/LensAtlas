# Zoom lens, 7 elements, 39.5 to 130.03 mm, f/3.8 to 12

- lens: US5825557A/table-3
- source: US5825557A
- example: Table 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.5 to 130.03
- f_number: 3.8 to 12
- half_field_deg: 28.7 to 9.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Two-group zoom lens". It has 7 elements
and 2 aspheric surfaces. The focal length is 39.5 to 130.03 mm at f/3.8 to 12, with a half field of
28.7 to 9.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.5 | 3.8 | 28.7 | 16 | 9.748308 |
| 2 | 63.69 | 6.2 | 18.75 | 10 | 30.577153 |
| 3 | 130.03 | 12 | 9.45 | 5 | 87.710055 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.703 | 2.09 | 1.6516 / 58.4 | element 1 |
| 2 | -97.255 | 2.1 | air |  |
| 3 | 87.26 | 2 | 1.49023 / 57.6 | element 2, asphere |
| 4 | -80.287 | 0.55 | air |  |
| 5 | 36.938 | 2.28 | 1.835 / 43 | element 3 |
| 6 | 14.139 | 0.19 | air |  |
| 7 | 13.541 | 5.71 | 1.48749 / 70.4 | element 4 |
| 8 | -12.032 | d8 | air |  |
| 9 | 368.14 | 1.3 | 1.49023 / 57.6 | element 5, asphere |
| 10 | 39.615 | 0.7 | air |  |
| 11 | 7735.94 | 3 | 1.68893 / 31.2 | element 6 |
| 12 | -41.655 | 4.18 | air |  |
| 13 | -10.678 | 1.3 | 1.713 / 53.9 | element 7 |
| 14 | -42.258 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -22.86 | -1.1245E-04 | -2.6858E-06 | 8.236E-08 | -1.3162E-09 |
| 9 | 2049.01 | 8.3565E-05 | -9.286E-07 | 2.6989E-08 | -2.1888E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 63.69 | mm | 0.255 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 130.03 | mm | 0.52 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Conic constants corrected: formula (A) of the patent has 1 - K C^2 Y^2 under the root, so its K
  is 1 more than the K of this table. The patent prints -21.8600 and 2050.0100.
