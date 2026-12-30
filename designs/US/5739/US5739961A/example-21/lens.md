# Zoom lens, 11 elements, 1 to 12.38 mm, f/1.85 to 2.6

- lens: US5739961A/example-21
- source: US5739961A
- example: Example 21, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.38
- f_number: 1.85 to 2.6
- half_field_deg: 34.75 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and one
aspheric surface. The focal length is 1 to 12.38 mm at f/1.85 to 2.6, with a half field of 34.75 to
3.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.75 | 0.17 | 4.42 | 2.1 | 1.010573 |
| 2 | 3.68 | not given | not given | 2.9 | 1.38 | 1.31 | 2.106758 |
| 3 | 12.38 | 2.6 | 3.2 | 4.72 | 0.25 | 1.8 | 0.934866 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.352 | 0.259 | 1.84666 / 23.8 | element 1 |
| 2 | 6.053 | 0.276 | air |  |
| 3 | 9.175 | 0.822 | 1.6968 / 55.5 | element 2 |
| 4 | -64.975 | 0.044 | air |  |
| 5 | 4.788 | 0.952 | 1.6968 / 55.5 | element 3 |
| 6 | 51.54 | d6 | air |  |
| 7 | 14.746 | 0.173 | 1.7725 / 49.6 | element 4 |
| 8 | 1.398 | 0.627 | air |  |
| 9 | -4.127 | 0.151 | 1.72 / 50.3 | element 5 |
| 10 | 1.98 | 0.173 | air |  |
| 11 | 2.291 | 0.476 | 1.84666 / 23.8 | element 6 |
| 12 | 14.349 | d12 | air |  |
| 13 | infinity | 0.324 | air | stop |
| 14 | 6.744 | 0.649 | 1.58313 / 59.4 | element 7 |
| 15 | -3.015 | 0.111 | air |  |
| 16 | -2.237 | 0.216 | 1.60342 / 38 | element 8 |
| 17 | -3.434 | d17 | air |  |
| 18 | 3.143 | 0.173 | 1.84666 / 23.8 | element 9, asphere |
| 19 | 1.751 | 0.736 | 1.51633 / 64.2 | element 10 |
| 20 | -6.323 | 0.043 | air |  |
| 21 | 50.546 | 0.411 | 1.48749 / 70.2 | element 11 |
| 22 | -6.75 | 1.082 | air |  |
| 23 | infinity | 1.082 | 1.51633 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -0.00000005554 | -1.037E-05 | -1.381E-07 | -2.999E-07 | 4.809E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 21 in text.md |
| f_2 | focal length | position 2 | 3.68 | mm | 0.0147 | printed | lens table of Example 21 in text.md |
| f_3 | focal length | position 3 | 12.38 | mm | 0.0495 | printed | lens table of Example 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
