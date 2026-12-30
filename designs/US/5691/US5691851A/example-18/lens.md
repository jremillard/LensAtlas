# Zoom lens, 12 elements, 28.8 to 101.93 mm, f/4.2 to 9

- lens: US5691851A/example-18
- source: US5691851A
- example: Example 18, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.93
- f_number: 4.2 to 9
- half_field_deg: 36.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 28.8 to 101.93 mm at f/4.2 to 9, with a half field of 36.9 to 12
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

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.2 | 36.9 | 0.98 | 8.81 | 2.8 | 10.82 | 7.040272 |
| 2 | 54.18 | not given | not given | 1.71 | 4.74 | 6.44 | 5.05 | 25.57651 |
| 3 | 101.93 | 9 | 12 | 3.51 | 0.94 | 9.76 | 1.32 | 55.82496 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 261.44 | 2.4 | 1.51633 / 64.2 | element 1 |
| 2 | -50.37 | d2 | air |  |
| 3 | -34.45 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 19.52 | 1.35 | air |  |
| 5 | 21.12 | 2.9 | 1.84665 / 23.8 | element 3 |
| 6 | 153.65 | d6 | air |  |
| 7 | 15.59 | 0.9 | 1.84665 / 23.8 | element 4 |
| 8 | 11.39 | 4.5 | 1.48749 / 70.2 | element 5 |
| 9 | -20.96 | 0.9 | 1.84665 / 23.8 | element 6 |
| 10 | -29.92 | 0.8 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -24.41 | 2.48 | 1.80518 / 25.4 | element 7, asphere |
| 13 | -46.79 | 0.23 | air |  |
| 14 | -39.64 | 1 | 1.65159 / 58.5 | element 8 |
| 15 | 137.86 | 5.8 | 1.77249 / 49.6 | element 9 |
| 16 | -14.51 | d16 | air | asphere |
| 17 | -28.3 | 2.3 | 1.84665 / 23.8 | element 10 |
| 18 | -19.96 | 0.3 | air |  |
| 19 | -25.92 | 1.3 | 1.69679 / 55.5 | element 11 |
| 20 | -87.84 | 3.58 | air |  |
| 21 | -18.45 | 1.5 | 1.77249 / 49.6 | element 12 |
| 22 | 320.35 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 5.02 | -6.76E-05 | -3.34E-07 | 0 |
| 16 | -2.65 | -1.12E-04 | 1.24E-07 | -1.1E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 18 in text.md |
| f_2 | focal length | position 2 | 54.18 | mm | 0.217 | printed | lens table of Example 18 in text.md |
| f_3 | focal length | position 3 | 101.93 | mm | 0.408 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 102.345). The
  patent means something else, or the number was misread.
