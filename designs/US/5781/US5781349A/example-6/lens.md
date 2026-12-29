# Zoom lens, 15 elements, 107.98 to 161.97 mm, f/3.6 to 4.5

- lens: US5781349A/example-6
- source: US5781349A
- example: Example 6, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 107.98 to 161.97
- f_number: 3.6 to 4.5
- half_field_deg: 22.6 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements and 2 aspheric
surfaces. The focal length is 107.98 to 161.97 mm at f/3.6 to 4.5, with a half field of 22.6 to 15.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d31 |
|---|---|---|---|---|---|
| 1 | 107.98 | 3.6 | 22.6 | 27.57 | 192.223393 |
| 2 | 134.98 | not given | not given | 12.72 | 225.161165 |
| 3 | 161.97 | 4.5 | 15.5 | 2.83 | 258.060075 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.45 | 5 | 1.60311 / 60.7 | element 1, asphere |
| 2 | 45.98 | 5.56 | air |  |
| 3 | 52.55 | 5.84 | 1.51633 / 64.2 | element 2 |
| 4 | 68.69 | 2.99 | air |  |
| 5 | 96.15 | 3.5 | 1.60311 / 60.7 | element 3 |
| 6 | 47.69 | 11.78 | air |  |
| 7 | 50.2 | 8 | 1.51633 / 64.2 | element 4 |
| 8 | 169.18 | 4.28 | air |  |
| 9 | -335.38 | 2 | 1.60311 / 60.7 | element 5 |
| 10 | 134.11 | 26.27 | air |  |
| 11 | -43.63 | 2 | 1.60311 / 60.7 | element 6 |
| 12 | 145.86 | 1.94 | air |  |
| 13 | 200.15 | 6.68 | 1.834 / 37.2 | element 7 |
| 14 | -118.67 | d14 | air |  |
| 15 | infinity | 0.54 | air | stop |
| 16 | 342.95 | 4.7 | 1.51633 / 64.2 | element 8 |
| 17 | -166.09 | 5.76 | air |  |
| 18 | -58.8 | 2.5 | 1.7725 / 49.6 | element 9 |
| 19 | -82.9 | 0.12 | air |  |
| 20 | 77.27 | 10.76 | 1.51633 / 64.2 | element 10 |
| 21 | -117.3 | 17.65 | air |  |
| 22 | -119.91 | 2.33 | 1.7859 / 44.2 | element 11 |
| 23 | 135.29 | 3.13 | air |  |
| 24 | 306.18 | 7.63 | 1.48749 / 70.2 | element 12 |
| 25 | -76.2 | 3.46 | air |  |
| 26 | -59.14 | 2.8 | 1.8061 / 41 | element 13 |
| 27 | -211.59 | 0.2 | air |  |
| 28 | 2391.07 | 7.89 | 1.48749 / 70.2 | element 14 |
| 29 | -69.64 | 0.2 | air |  |
| 30 | 342.89 | 6.5 | 1.48749 / 70.2 | element 15 |
| 31 | -110 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.7311 | 1.539E-07 | 3.127E-11 | 2.531E-14 | -2.369E-17 | 1.169E-20 |
| 31 | -0.5454 | 6.294E-07 | 1.65E-10 | -1.052E-13 | 8.892E-17 | -2.415E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 107.98 | mm | 0.432 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 134.98 | mm | 0.54 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 161.97 | mm | 0.648 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
