# Zoom lens, 17 elements, 37.69 to 278.76 mm, f/4.23 to 5.9

- lens: US6061186A/example-1
- source: US6061186A
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.69 to 278.76
- f_number: 4.23 to 5.9
- half_field_deg: 29.85 to 4.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and one
aspheric surface. The focal length is 37.69 to 278.76 mm at f/4.23 to 5.9, with a half field of
29.85 to 4.45 degrees. The table gives 3 positions.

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
| 1 | 37.69 | 4.23 | 29.85 | 1.4 | 24.29 | 23.69 | 3.35 | 49.32613 |
| 2 | 102.51 | not given | not given | 35.54 | 13.71 | 16.06 | 5.06 | 62.53885 |
| 3 | 278.76 | 5.9 | 4.45 | 56.58 | 1.13 | 9.62 | 0.61 | 79.91414 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.18 | 2.5 | 1.84665 / 23.8 | element 1 |
| 2 | 64.78 | 10.6 | 1.48749 / 70.2 | element 2 |
| 3 | -1497.98 | 0.15 | air |  |
| 4 | 68.96 | 6.9 | 1.60311 / 60.7 | element 3 |
| 5 | 325.78 | d5 | air |  |
| 6 | 45.68 | 1.8 | 1.804 / 46.6 | element 4 |
| 7 | 16.23 | 6.8 | air |  |
| 8 | -42.49 | 1.7 | 1.77249 / 49.6 | element 5 |
| 9 | 66.29 | 0.2 | air |  |
| 10 | 29.37 | 5 | 1.84665 / 23.8 | element 6 |
| 11 | -47.45 | 0.76 | air |  |
| 12 | -31.24 | 1.5 | 1.88299 / 40.8 | element 7 |
| 13 | 115.08 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 24.76 | 4.8 | 1.58312 / 59.4 | element 8, asphere |
| 16 | -56.87 | 0.2 | air |  |
| 17 | 55 | 5 | 1.51633 / 64.2 | element 9 |
| 18 | -27.15 | 1.3 | 1.8348 / 42.7 | element 10 |
| 19 | 41277.95 | 0.2 | air |  |
| 20 | 24.64 | 4 | 1.51633 / 64.2 | element 11 |
| 21 | -95.27 | 1.2 | 1.8348 / 42.7 | element 12 |
| 22 | 20.04 | d22 | air |  |
| 23 | -33992.31 | 4.6 | 1.804 / 46.6 | element 13 |
| 24 | -32.71 | 1.47 | air |  |
| 25 | -26.2 | 1.6 | 1.84665 / 23.8 | element 14 |
| 26 | -45.78 | 0.2 | air |  |
| 27 | 46.87 | 6.2 | 1.48749 / 70.2 | element 15 |
| 28 | -82.81 | d28 | air |  |
| 29 | 117.91 | 1.6 | 1.71299 / 53.8 | element 16 |
| 30 | 30.03 | 3.2 | 1.84665 / 23.8 | element 17 |
| 31 | 36.35 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.253119 | -3.15057E-06 | -1.14982E-09 | 1.61534E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.69 | mm | 0.151 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 102.51 | mm | 0.41 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 278.76 | mm | 1.12 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 97.6541). The
  patent prints spaces for this position that do not give them.
