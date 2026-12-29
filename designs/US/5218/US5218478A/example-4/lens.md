# Zoom lens, 4 elements, 39.3 to 67.7 mm, f/5.7 to 9.8

- lens: US5218478A/example-4
- source: US5218478A
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 67.7
- f_number: 5.7 to 9.8
- half_field_deg: 28.8 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 4 elements and
one aspheric surface. The focal length is 39.3 to 67.7 mm at f/5.7 to 9.8, with a half field of 28.8
to 17.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 39.3 | 5.7 | 28.8 | 22.37 | 8.827925 |
| 2 | 52.45 | not given | not given | 17.12 | 21.541217 |
| 3 | 67.7 | 9.8 | 17.7 | 13.58 | 36.31007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.2 | 1.5 | 1.58306 / 30.2 | element 1, asphere |
| 2 | 21.12 | 9.37 | air |  |
| 3 | -659.33 | 2.5 | 1.497 / 81.6 | element 2 |
| 4 | -19.37 | 1.5 | air |  |
| 5 | infinity | 4 | air | stop |
| 6 | -51.76 | 2 | 1.51633 / 64.1 | element 3 |
| 7 | -18.55 | d7 | air |  |
| 8 | -21.58 | 1.7 | 1.7725 / 49.6 | element 4 |
| 9 | -2190.87 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.88E-05 | -1.38E-08 | -5.05E-09 | 3.38E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 52.45 | mm | 0.21 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
