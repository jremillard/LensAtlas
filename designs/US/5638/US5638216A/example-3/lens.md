# Zoom lens, 12 elements, 1 to 9.65 mm, f/1.7 to 2.4

- lens: US5638216A/example-3
- source: US5638216A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.65
- f_number: 1.7 to 2.4
- half_field_deg: 27.7 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and one
aspheric surface. The focal length is 1 to 9.65 mm at f/1.7 to 2.4, with a half field of 27.7 to 3.1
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 27.7 | 0.11 | 3.69 | 1.37 | 0.5112494 |
| 2 | 2.32 | not given | not given | 1.74 | 2.06 | 0.88 | 0.9994516 |
| 3 | 9.65 | 2.4 | 3.1 | 3.36 | 0.44 | 1.46 | 0.4268496 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8952 | 0.1625 | 1.80518 / 25.4 | element 1 |
| 2 | 4.1225 | 0.9375 | 1.60311 / 60.7 | element 2 |
| 3 | -17.6887 | 0.025 | air |  |
| 4 | 3.2344 | 0.5 | 1.63854 / 55.4 | element 3 |
| 5 | 5.9277 | d5 | air |  |
| 6 | 4.5269 | 0.1125 | 1.6968 / 55.5 | element 4 |
| 7 | 1.1374 | 0.6 | air |  |
| 8 | -1.7644 | 0.1 | 1.51633 / 64.2 | element 5 |
| 9 | 1.5933 | 0.15 | air |  |
| 10 | 1.8639 | 0.3125 | 1.84666 / 23.8 | element 6 |
| 11 | 4.8884 | d11 | air |  |
| 12 | infinity | 0.2575 | air | stop |
| 13 | 8.5679 | 0.5625 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -2.9851 | 0.125 | air |  |
| 15 | -2.2031 | 0.125 | 1.80518 / 25.4 | element 8 |
| 16 | -3.2368 | 0.0187 | air |  |
| 17 | 2.862 | 0.35 | 1.51602 / 56.8 | element 9 |
| 18 | 6.9078 | d18 | air |  |
| 19 | 4.6284 | 0.1125 | 1.84666 / 23.8 | element 10 |
| 20 | 2.1355 | 0.1 | air |  |
| 21 | 2.7094 | 0.4375 | 1.51633 / 64.2 | element 11 |
| 22 | -6.7489 | 0.0187 | air |  |
| 23 | 2.9599 | 0.375 | 1.48749 / 70.2 | element 12 |
| 24 | -17.0381 | 1.375 | air |  |
| 25 | infinity | 0.75 | 1.51633 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 8.47178E-04 | -8.29921E-04 | 6.18231E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.32 | mm | 0.00928 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 9.65 | mm | 0.0386 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 2.33745). The
  patent means something else, or the number was misread.
