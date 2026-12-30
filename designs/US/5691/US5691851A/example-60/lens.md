# Zoom lens, 6 elements, 28.32 to 90.13 mm, f/3.61 to 9

- lens: US5691851A/example-60
- source: US5691851A
- example: Example 60, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.32 to 90.13
- f_number: 3.61 to 9
- half_field_deg: 37.4 to 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 6 aspheric
surfaces. The focal length is 28.32 to 90.13 mm at f/3.61 to 9, with a half field of 37.4 to 13.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.32 | 3.61 | 37.4 | 8.34 | 3.65 | 3.75 | 0.88 | 16.3 | 6.482234 |
| 2 | 50.79 | not given | not given | 4.27 | 10.67 | 7.05 | 5.28 | 4.47 | 35.911518 |
| 3 | 90.13 | 9 | 13.5 | 1.59 | 0.82 | 7.78 | 7.36 | 3.27 | 62.717095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.6 | 1.3 | 1.49699 / 81.6 | element 1 |
| 2 | 31 | d2 | air | asphere |
| 3 | 220.75 | 1.6 | 1.48749 / 70.2 | element 2 |
| 4 | 46.13 | d4 | air | asphere |
| 5 | 11.73 | 2.8 | 1.51633 / 64.2 | element 3, asphere |
| 6 | 127.74 | d6 | air |  |
| 7 | infinity | 1.35 | air | stop |
| 8 | -19.05 | 2.8 | 1.80518 / 25.4 | element 4, asphere |
| 9 | -73.28 | d9 | air |  |
| 10 | 956.98 | 4.5 | 1.77249 / 49.6 | element 5 |
| 11 | -16.14 | d11 | air | asphere |
| 12 | -15.53 | 1.8 | 1.63999 / 60 | element 6, asphere |
| 13 | -196.08 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.5012 | -5.015E-07 | 2.129E-08 | 9.775E-13 |
| 4 | 1.09 | -1.301E-06 | -2.099E-08 | -3.339E-10 |
| 5 | 0.006031 | -1.005E-05 | 1.109E-07 | -2.227E-09 |
| 8 | 6.733 | 4.456E-06 | 2.597E-07 | 3.168E-08 |
| 11 | -1.15 | -2.883E-05 | -3.543E-08 | 3.957E-10 |
| 12 | -0.2731 | 1.062E-05 | -1.954E-08 | 2.997E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.32 | mm | 0.113 | printed | lens table of Example 60 in text.md |
| f_2 | focal length | position 2 | 50.79 | mm | 0.203 | printed | lens table of Example 60 in text.md |
| f_3 | focal length | position 3 | 90.13 | mm | 0.361 | printed | lens table of Example 60 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
