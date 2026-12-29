# Zoom lens, 8 elements, 28.95 to 68.14 mm, f/5.7 to 8

- lens: US5844725A/example-2
- source: US5844725A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 68.14
- f_number: 5.7 to 8
- half_field_deg: 36.7 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 8 elements and one
aspheric surface. The focal length is 28.95 to 68.14 mm at f/5.7 to 8, with a half field of 36.7 to
17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 28.95 | 5.7 | 36.7 | 11.12 | 6.517046 |
| 2 | 45.08 | not given | not given | 5.58 | 22.695471 |
| 3 | 68.14 | 8 | 17.65 | 2.21 | 45.853097 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.55 | 1.5 | 1.6727 / 32.1 | element 1 |
| 2 | 198.34 | 1.34 | air |  |
| 3 | -16.84 | 1.28 | 1.6691 / 55.4 | element 2 |
| 4 | 54.83 | 2 | air | asphere |
| 5 | 47.16 | 2.61 | 1.48749 / 70.2 | element 3 |
| 6 | -21.31 | 0.19 | air |  |
| 7 | 45.95 | 0.89 | 1.80518 / 25.4 | element 4 |
| 8 | 21.81 | 3.69 | 1.51633 / 64.2 | element 5 |
| 9 | -12.02 | 0.7 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -54.77 | 3.9 | 1.58144 / 40.8 | element 6 |
| 12 | -13.08 | 1.49 | air |  |
| 13 | -12.05 | 1.2 | 1.713 / 53.8 | element 7 |
| 14 | -55.46 | 2.93 | air |  |
| 15 | -15.21 | 1.3 | 1.713 / 53.8 | element 8 |
| 16 | -71.79 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.776E-04 | 1.568E-06 | 1.28E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.95 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 45.08 | mm | 0.18 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68.14 | mm | 0.273 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
