# Zoom lens, 14 elements, 28.84 to 101.28 mm, f/3.7 to 8.2

- lens: US5523888A/example-5
- source: US5523888A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.28
- f_number: 3.7 to 8.2
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 28.84 to 101.28 mm at f/3.7 to 8.2, with a half field of 36.9
to 12.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.7 | 36.9 | 7.57 | 1.8 | 12.37 | 5.009523 |
| 2 | 53.5 | not given | not given | 3.48 | 11.38 | 5.84 | 21.255402 |
| 3 | 101.28 | 8.2 | 12.05 | 0.61 | 22.11 | 0.67 | 48.122713 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -95.52 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 32.09 | 1.15 | air |  |
| 3 | 53.75 | 1.2 | 1.713 / 53.8 | element 2 |
| 4 | 28.12 | 0.42 | air |  |
| 5 | 27.91 | 2.6 | 1.80518 / 25.4 | element 3 |
| 6 | 105.55 | d6 | air |  |
| 7 | 34.52 | 0.9 | 1.84666 / 23.8 | element 4 |
| 8 | 18.13 | 2.5 | 1.48749 / 70.2 | element 5 |
| 9 | 91.8 | 0.3 | air |  |
| 10 | 29.06 | 2.8 | 1.618 / 63.4 | element 6 |
| 11 | -50.01 | d11 | air |  |
| 12 | infinity | 1.4 | air | stop |
| 13 | -16.92 | 0.8 | 1.64769 / 33.8 | element 7 |
| 14 | -64.83 | 1.1 | air |  |
| 15 | -103.91 | 0.8 | 1.48749 / 70.2 | element 8 |
| 16 | 27.47 | 2.68 | 1.84666 / 23.8 | element 9 |
| 17 | -44.26 | 3.43 | air |  |
| 18 | 46.8 | 1.1 | 1.84666 / 23.8 | element 10 |
| 19 | 12.37 | 5.6 | 1.58313 / 59.4 | element 11 |
| 20 | -21.95 | d20 | air | asphere |
| 21 | -62.18 | 3.6 | 1.84666 / 23.8 | element 12 |
| 22 | -20.46 | 0.15 | air |  |
| 23 | -23.83 | 1.3 | 1.8061 / 41 | element 13 |
| 24 | 138.77 | 5.31 | air |  |
| 25 | -17.74 | 1.5 | 1.7859 / 44.2 | element 14 |
| 26 | -52.95 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -0.9971 | 6.923E-06 | -4.313E-08 | -1.302E-09 | 2.974E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 53.5 | mm | 0.214 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 101.28 | mm | 0.405 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 101.832). The
  patent means something else, or the number was misread.
