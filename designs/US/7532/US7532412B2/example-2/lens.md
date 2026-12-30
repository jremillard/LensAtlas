# Zoom lens, 16 elements, 18.6 to 241.2 mm, f/3.6 to 5.88

- lens: US7532412B2/example-2
- source: US7532412B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 241.2
- f_number: 3.6 to 5.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having image stabilizing function".
It has 16 elements and 3 aspheric surfaces. The focal length is 18.6 to 241.2 mm at f/3.6 to 5.88.
The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | not given | 1.71 | 24.63 | 0.01 | 1.94 | 11.83 | 38.141745 |
| 2 | 50.9 | not given | not given | 27.19 | 13.03 | 2.04 | 6.16 | 7.62 | 54.92063 |
| 3 | 241.2 | 5.88 | not given | 59.22 | 1.48 | 2.61 | 8.51 | 5.26 | 70.837655 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.64 | 1.4 | 1.834 / 37.16 | element 1 |
| 2 | 54.95 | 8.31 | 1.497 / 81.54 | element 2 |
| 3 | -452.07 | 0.12 | air |  |
| 4 | 51.3 | 5.99 | 1.497 / 81.54 | element 3 |
| 5 | 341.22 | d5 | air |  |
| 6 | 78.63 | 1.2 | 1.772 / 49.6 | element 4, asphere |
| 7 | 13.7 | 5.72 | air |  |
| 8 | -39.93 | 1 | 1.883 / 40.76 | element 5 |
| 9 | 38.69 | 0.15 | air |  |
| 10 | 24.28 | 4.31 | 1.847 / 23.93 | element 6 |
| 11 | -27.63 | 0.86 | air |  |
| 12 | -18.41 | 1 | 1.804 / 46.57 | element 7 |
| 13 | 290.28 | d13 | air |  |
| 14 | infinity | 1.59 | air | stop |
| 15 | 35.84 | 3.31 | 1.487 / 70.23 | element 8 |
| 16 | -26.24 | d16 | air |  |
| 17 | 24.78 | 4.31 | 1.497 / 81.54 | element 9 |
| 18 | -17.9 | 0.9 | 1.805 / 25.42 | element 10 |
| 19 | -90.16 | d19 | air |  |
| 20 | -95.34 | 2.94 | 1.805 / 25.42 | element 11, asphere |
| 21 | -14.68 | 0.8 | 1.713 / 53.87 | element 12 |
| 22 | 239.21 | 0.67 | air |  |
| 23 | -48.15 | 1.2 | 1.835 / 42.72 | element 13 |
| 24 | 80.42 | d24 | air |  |
| 25 | 44.06 | 5.13 | 1.487 / 70.23 | element 14 |
| 26 | -21.19 | 0.2 | air | asphere |
| 27 | 129.67 | 3.72 | 1.487 / 70.23 | element 15 |
| 28 | -29.9 | 1.13 | air |  |
| 29 | -17.06 | 1.63 | 1.834 / 37.16 | element 16 |
| 30 | -45.97 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -80.993 | 2.4719E-05 | -1.0459E-07 | 6.828E-10 | -2.8156E-12 | 7.291E-15 |
| 20 | 57.359 | 9.7457E-06 | 4.0645E-08 | 0 | 0 | 0 |
| 26 | -1.7203 | -2.7024E-05 | -2.4741E-08 | -1.286E-09 | 1.7637E-11 | -9.3308E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50.9 | mm | 0.204 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 241.2 | mm | 0.965 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 51.1701), `f_3`
  (calculated 242.221). The patent means something else, or the number was misread.
