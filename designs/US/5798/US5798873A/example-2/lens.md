# Zoom lens, 6 elements, 39.1 to 77.77 mm, f/4.66 to 9.27

- lens: US5798873A/example-2
- source: US5798873A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 77.77
- f_number: 4.66 to 9.27
- half_field_deg: 28.95 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 6 elements and
one aspheric surface. The focal length is 39.1 to 77.77 mm at f/4.66 to 9.27, with a half field of
28.95 to 15.55 degrees. The table gives 3 positions.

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
| 1 | 39.1 | 4.66 | 28.95 | 9.5 | 11.615217 |
| 2 | 50.97 | not given | not given | 6.05 | 22.245056 |
| 3 | 77.77 | 9.27 | 15.55 | 2.13 | 46.277033 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.77 | 2 | 1.56383 / 60.7 | element 1 |
| 2 | 83.38 | 0.95 | air |  |
| 3 | -16.68 | 3.36 | 1.80609 / 41 | element 2 |
| 4 | 21.7 | 0.19 | air |  |
| 5 | 35.11 | 3.41 | 1.48749 / 70.2 | element 3 |
| 6 | -16.07 | 0.15 | air |  |
| 7 | 44.17 | 2.32 | 1.53171 / 48.9 | element 4 |
| 8 | -17.97 | 1.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -39.95 | 2 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -29.96 | 6.02 | air |  |
| 12 | -10.15 | 1.1 | 1.69679 / 55.5 | element 6 |
| 13 | -38.43 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.815E-05 | 4.717E-07 | 3.099E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50.97 | mm | 0.204 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 77.77 | mm | 0.311 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
