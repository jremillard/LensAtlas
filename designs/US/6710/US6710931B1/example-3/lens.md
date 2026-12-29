# Zoom projection lens, 10 elements, 28.91 to 86.87 mm, f/4.16 to 5.88

- lens: US6710931B1/example-3
- source: US6710931B1
- example: Example 3, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.91 to 86.87
- f_number: 4.16 to 5.88
- half_field_deg: 36.8 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and image pickup
apparatus and image projection apparatus using the same". It has 10 elements and one aspheric
surface. The focal length is 28.91 to 86.87 mm at f/4.16 to 5.88, with a half field of 36.8 to 14
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 28.91 | 4.16 | 36.8 | 38.34 | 1.89 | 15.04 | 38.340592 |
| 2 | 50.03 | not given | not given | 14.02 | 8.09 | 8.84 | 11.61 |
| 3 | 86.87 | 5.88 | 14 | 0.97 | 14.94 | 1.99 | 34.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.239 | 1.8 | 1.666718 / 48.3 | element 1 |
| 2 | 19.88 | 9.03 | air |  |
| 3 | -78.719 | 1.6 | 1.622992 / 58.2 | element 2 |
| 4 | 55.339 | 0.15 | air |  |
| 5 | 32.137 | 2.71 | 1.84666 / 23.8 | element 3 |
| 6 | 57.907 | d6 | air |  |
| 7 | 39.559 | 1 | 1.84666 / 23.8 | element 4 |
| 8 | 21.679 | 4.14 | 1.603112 / 60.6 | element 5 |
| 9 | -77.549 | 0.1 | air |  |
| 10 | 34.078 | 2.48 | 1.622992 / 58.2 | element 6 |
| 11 | -507.551 | d11 | air |  |
| 12 | infinity | 1.72 | air | stop |
| 13 | -85.718 | 0.8 | 1.666718 / 48.3 | element 7 |
| 14 | 11.985 | 2.87 | 1.762001 / 40.1 | element 8 |
| 15 | 49.521 | d15 | air |  |
| 16 | -110.546 | 1 | 1.58306 / 30.2 | element 9 |
| 17 | 113.098 | 0.79 | air | asphere |
| 18 | -185.957 | 2.27 | 1.51633 / 64.1 | element 10 |
| 19 | -28.408 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 2.38066E-05 | 1.4985E-07 | -1.89543E-09 | 1.00939E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.91 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50.03 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 86.87 | mm | 0.347 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
