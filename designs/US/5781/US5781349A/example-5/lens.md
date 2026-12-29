# Zoom lens, 14 elements, 108.61 to 162.92 mm, f/3.6 to 4.5

- lens: US5781349A/example-5
- source: US5781349A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 108.61 to 162.92
- f_number: 3.6 to 4.5
- half_field_deg: 22.5 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and 2 aspheric
surfaces. The focal length is 108.61 to 162.92 mm at f/3.6 to 4.5, with a half field of 22.5 to 15.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d29 |
|---|---|---|---|---|---|
| 1 | 108.61 | 3.6 | 22.5 | 27.16 | 199.593312 |
| 2 | 135.76 | not given | not given | 13.01 | 234.020736 |
| 3 | 162.92 | 4.5 | 15.4 | 3.57 | 268.468681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67 | 5 | 1.51633 / 64.2 | element 1, asphere |
| 2 | 47.64 | 12.65 | air |  |
| 3 | 91.73 | 3.7 | 1.51633 / 64.2 | element 2 |
| 4 | 68.01 | 8.77 | air |  |
| 5 | 55.84 | 7.68 | 1.51633 / 64.2 | element 3 |
| 6 | 128.14 | 4.24 | air |  |
| 7 | -537.03 | 2 | 1.51633 / 64.2 | element 4 |
| 8 | 91.96 | 34.82 | air |  |
| 9 | -42.11 | 2.3 | 1.60311 / 60.7 | element 5 |
| 10 | 142.93 | 0.28 | air |  |
| 11 | 162.1 | 6.69 | 1.834 / 37.2 | element 6 |
| 12 | -119.41 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 1113.64 | 6.36 | 1.51633 / 64.2 | element 7 |
| 15 | -127.45 | 3.86 | air |  |
| 16 | -56.05 | 2.7 | 1.72 / 50.3 | element 8 |
| 17 | -81.29 | 0.19 | air |  |
| 18 | 75.45 | 12.47 | 1.51633 / 64.2 | element 9 |
| 19 | -121.02 | 15.51 | air |  |
| 20 | -143.5 | 2.69 | 1.7859 / 44.2 | element 10 |
| 21 | 124.51 | 1.73 | air |  |
| 22 | 283.43 | 9.09 | 1.48749 / 70.2 | element 11 |
| 23 | -68.97 | 4.03 | air |  |
| 24 | -55.56 | 2.9 | 1.8061 / 41 | element 12 |
| 25 | -173.15 | 0.2 | air |  |
| 26 | 1334.2 | 9.03 | 1.48749 / 70.2 | element 13 |
| 27 | -75.61 | 0.2 | air |  |
| 28 | 837.6 | 7.38 | 1.48749 / 70.2 | element 14 |
| 29 | -104.92 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.8503 | 1.912E-07 | -3.255E-14 | 6.41E-14 | -4.41E-17 | 1.665E-20 |
| 29 | -0.2264 | 5.806E-07 | 2.177E-10 | -1.886E-13 | 1.482E-16 | -3.475E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 108.61 | mm | 0.434 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 135.76 | mm | 0.543 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 162.92 | mm | 0.652 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
