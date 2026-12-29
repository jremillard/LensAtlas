# Zoom lens, 10 elements, 29 to 101 mm, f/3.26 to 8.2

- lens: US5691851A/example-46
- source: US5691851A
- example: Example 46, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101
- f_number: 3.26 to 8.2
- half_field_deg: 36.75 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 4 aspheric
surfaces. The focal length is 29 to 101 mm at f/3.26 to 8.2, with a half field of 36.75 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.26 | 36.75 | 8.18 | 2.2 | 3.31 | 15.48 | 8.104776 |
| 2 | 50.86 | not given | not given | 5.77 | 5.2 | 2.79 | 6.89 | 29.491118 |
| 3 | 101 | 8.2 | 12.1 | 1.13 | 12.29 | 0.52 | 1.01 | 65.233281 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -347.24 | 1.3 | 1.77249 / 49.6 | element 1, asphere |
| 2 | 17.69 | 3.12 | air |  |
| 3 | 21.95 | 2.7 | 1.80518 / 25.4 | element 2 |
| 4 | 45.05 | d4 | air |  |
| 5 | 17.25 | 1 | 1.80518 / 25.4 | element 3, asphere |
| 6 | 11.74 | 5.7 | 1.48749 / 70.2 | element 4 |
| 7 | -26.86 | d7 | air |  |
| 8 | -18.37 | 1 | 1.71999 / 50.3 | element 5 |
| 9 | 55.71 | 2 | 1.68893 / 31.1 | element 6 |
| 10 | -36.03 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 74.83 | 1.1 | 1.84665 / 23.8 | element 7 |
| 13 | 27.5 | 3.9 | 1.58312 / 59.4 | element 8 |
| 14 | -18.57 | d14 | air | asphere |
| 15 | -50.63 | 2.2 | 1.84665 / 23.8 | element 9 |
| 16 | -30.58 | 5.07 | air |  |
| 17 | -21.09 | 1.5 | 1.77249 / 49.6 | element 10 |
| 18 | 64.43 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.618E-09 | -1.654E-08 | 1.046E-11 |
| 5 | 0 | -8.775E-06 | 2.009E-08 | 0 |
| 14 | 0 | 2.651E-05 | 2.72E-08 | 0 |
| 18 | 0 | -1.017E-05 | 6.138E-09 | 2.72E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 46 in text.md |
| f_2 | focal length | position 2 | 50.86 | mm | 0.203 | printed | lens table of Example 46 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Example 46 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
