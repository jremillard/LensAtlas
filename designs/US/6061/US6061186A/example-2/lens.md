# Zoom lens, 17 elements, 37.54 to 224.77 mm, f/3.96 to 5.6

- lens: US6061186A/example-2
- source: US6061186A
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.54 to 224.77
- f_number: 3.96 to 5.6
- half_field_deg: 29.95 to 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and one
aspheric surface. The focal length is 37.54 to 224.77 mm at f/3.96 to 5.6, with a half field of
29.95 to 5.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 37.54 | 3.96 | 29.95 | 1.4 | 22.88 | 23.16 | 4.24 | 46.263595 |
| 2 | 91.86 | not given | not given | 31.82 | 12.87 | 17.61 | 3.82 | 62.281699 |
| 3 | 224.77 | 5.6 | 5.5 | 49.3 | 1.97 | 12.65 | 0.92 | 81.114363 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102 | 2.5 | 1.84665 / 23.8 | element 1 |
| 2 | 62.64 | 10.6 | 1.48749 / 70.2 | element 2 |
| 3 | -1069.4 | 0.15 | air |  |
| 4 | 67.87 | 6.9 | 1.60311 / 60.7 | element 3 |
| 5 | 372.53 | d5 | air |  |
| 6 | 44.11 | 1.8 | 1.804 / 46.6 | element 4 |
| 7 | 15.65 | 5.83 | air |  |
| 8 | -39.45 | 1.7 | 1.77249 / 49.6 | element 5 |
| 9 | 81.5 | 0.2 | air |  |
| 10 | 29.14 | 3.9 | 1.84665 / 23.8 | element 6 |
| 11 | -49.26 | 0.68 | air |  |
| 12 | -30.88 | 1.5 | 1.88299 / 40.8 | element 7 |
| 13 | 135.23 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 24.91 | 4.8 | 1.58312 / 59.4 | element 8, asphere |
| 16 | -59.43 | 0.2 | air |  |
| 17 | 54.73 | 5 | 1.51633 / 64.2 | element 9 |
| 18 | -28.26 | 1.3 | 1.8348 / 42.7 | element 10 |
| 19 | -2714.66 | 0.2 | air |  |
| 20 | 25.93 | 4 | 1.51633 / 64.2 | element 11 |
| 21 | -111.53 | 1.2 | 1.8348 / 42.7 | element 12 |
| 22 | 20.31 | d22 | air |  |
| 23 | -103252.75 | 5 | 1.804 / 46.6 | element 13 |
| 24 | -32.47 | 1.44 | air |  |
| 25 | -26.39 | 1.6 | 1.84665 / 23.8 | element 14 |
| 26 | -45.87 | 0.2 | air |  |
| 27 | 47.51 | 6.5 | 1.48749 / 70.2 | element 15 |
| 28 | -81 | d28 | air |  |
| 29 | 124.65 | 2 | 1.71299 / 53.8 | element 16 |
| 30 | 34.05 | 3 | 1.84665 / 23.8 | element 17 |
| 31 | 39.04 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.352249 | -3.07459E-06 | 4.8003E-10 | 1.30188E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.54 | mm | 0.15 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 91.86 | mm | 0.367 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 224.77 | mm | 0.899 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
