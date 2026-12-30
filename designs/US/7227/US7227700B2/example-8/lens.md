# Zoom lens, 9 elements, 6.28 to 12.4 mm, f/2.04 to 2

- lens: US7227700B2/example-8
- source: US7227700B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 12.4
- f_number: 2.04 to 2
- half_field_deg: 43.16 to 21.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 6.28 to 12.4 mm at f/2.04 to 2, with a half field of 43.16 to
21.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d21 |
|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.04 | 43.165 | 14.1584 | 3.87203 | 0.990052 |
| 2 | 8.2 | not given | 43.165 | 8.64853 | 6.60367 | 0.990051 |
| 3 | 12.4 | 2 | 21.5825 | 2.54436 | 12.57914 | 0.990028 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.0338 | 1.5 | 1.754 / 45.53 | element 1 |
| 2 | 5.9416 | 5.2 | air | asphere |
| 3 | -28.1184 | 1 | 1.497 / 81.61 | element 2 |
| 4 | 22.102 | 0.8 | air |  |
| 5 | 17.1037 | 2.3 | 1.85026 / 32.35 | element 3 |
| 6 | 253.088 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.9736 | 3 | 1.58332 / 59.1 | element 4, asphere |
| 9 | -19.9349 | 0.5 | air | asphere |
| 10 | 21.6625 | 3.2063 | 1.603 / 65.47 | element 5 |
| 11 | -55.703 | 0.8 | 1.79504 / 28.55 | element 6 |
| 12 | 7.3512 | 1 | air |  |
| 13 | -34.8392 | 2.1 | 1.497 / 81.61 | element 7 |
| 14 | -8.9814 | d14 | air |  |
| 15 | 17.9579 | 3.5 | 1.58332 / 59.1 | element 8, conic |
| 16 | -27.1609 | 1 | 1.80809 / 22.76 | element 9 |
| 17 | -86.6139 | 2.43436 | air |  |
| 18 | infinity | 1.72 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.7071 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4464 | -2.1841E-05 | -1.9596E-07 | 1.2263E-08 | -4.5984E-10 |
| 8 | -0.3976 | -1.2475E-04 | 1.0008E-07 | 0 | 0 |
| 9 | -11.3826 | 1.8613E-05 | 7.5599E-07 | 0 | 0 |
| 15 | 1.7379 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99 | mm | 0.006 | printed | lens table of Example 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.165 deg, position 1 | 5.7 | mm | 0.114 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 8.2 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99 | mm | 0.006 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 12.4 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99 | mm | 0.0062 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
