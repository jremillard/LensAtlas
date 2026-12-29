# Zoom lens, 6 elements, 39.1 to 74.49 mm, f/4.66 to 8.88

- lens: US5798873A/example-4
- source: US5798873A
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 74.49
- f_number: 4.66 to 8.88
- half_field_deg: 28.95 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 6 elements and
one aspheric surface. The focal length is 39.1 to 74.49 mm at f/4.66 to 8.88, with a half field of
28.95 to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.1 | 4.66 | 28.95 | 9.04 | 11.968121 |
| 2 | 50.23 | not given | not given | 6.82 | 18.38489 |
| 3 | 74.49 | 8.88 | 16.2 | 2.13 | 44.200703 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.76 | 2 | 1.58267 / 46.4 | element 1 |
| 2 | 79.15 | 0.93 | air |  |
| 3 | -16.47 | 3.26 | 1.834 / 37.2 | element 2 |
| 4 | 21.87 | 0.2 | air |  |
| 5 | 35.94 | 3.04 | 1.48749 / 70.2 | element 3 |
| 6 | -15.74 | 0.15 | air |  |
| 7 | 41.29 | 2.44 | 1.54072 / 47.2 | element 4 |
| 8 | -17.31 | 1.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -37.3 | 2 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -30.76 | 6.02 | air |  |
| 12 | -9.26 | 1.1 | 1.60311 / 60.7 | element 6 |
| 13 | -36.12 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 7.247E-05 | 4.969E-07 | 3.2E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 74.49 | mm | 0.298 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50.23 | mm | 0.201 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 46.0766). The
  patent means something else, or the number was misread.
