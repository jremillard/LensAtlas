# Zoom lens, 5 elements, 5.94 to 11.32 mm, f/2.88 to 3.92

- lens: US7061685B2/embodiment-2
- source: US7061685B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.94 to 11.32
- f_number: 2.88 to 3.92
- half_field_deg: 29.4 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 5.94 to 11.32 mm at f/2.88 to 3.92, with a half field of 29.4
to 16.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.94 | 2.88 | 29.4 | 10 | 1.88 | 6.5 | 1.645162 |
| 2 | 8.47 | not given | not given | 4.95 | 2.36 | 8.41 | 1.648669 |
| 3 | 11.32 | 3.92 | 16.5 | 1.83 | 2.44 | 10.71 | 1.649249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.887 | 1.2 | 1.85 / 40.1 | element 1 |
| 2 | 4.252 | 1.4 | air | asphere |
| 3 | 7.594 | 1.5 | 1.84666 / 23.9 | element 2 |
| 4 | 28.518 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.46 | 1.9 | 1.7725 / 49.6 | element 3, asphere |
| 7 | -34.134 | 0.2 | air |  |
| 8 | 62.804 | 0.9 | 1.8331 / 23.9 | element 4 |
| 9 | 4.552 | d9 | air | asphere |
| 10 | 50.067 | 1.3 | 1.48749 / 70.2 | element 5 |
| 11 | -7.978 | d11 | air |  |
| 12 | infinity | 1 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.4512 | 2.86883E-03 | -7.56312E-05 | 2.21524E-06 | -2.94019E-08 |
| 6 | 0.105429 | -5.83774E-04 | -1.82882E-06 | -7.07247E-06 | 2.1946E-07 |
| 9 | 0 | 2.36157E-03 | 3.05508E-04 | -3.90876E-05 | 4.81403E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.94 | mm | 0.0238 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.47 | mm | 0.0339 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 11.32 | mm | 0.0453 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
