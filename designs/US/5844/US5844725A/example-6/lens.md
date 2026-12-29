# Zoom lens, 8 elements, 29.01 to 77.73 mm, f/5.7 to 9.8

- lens: US5844725A/example-6
- source: US5844725A
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.01 to 77.73
- f_number: 5.7 to 9.8
- half_field_deg: 36.7 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 8 elements and one
aspheric surface. The focal length is 29.01 to 77.73 mm at f/5.7 to 9.8, with a half field of 36.7
to 15.55 degrees. The table gives 3 positions.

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
| 1 | 29.01 | 5.7 | 36.7 | 12.38 | 6.443177 |
| 2 | 56.78 | not given | not given | 4.5 | 34.480118 |
| 3 | 77.73 | 9.8 | 15.55 | 2.29 | 55.531262 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.22 | 1.5 | 1.58144 / 40.8 | element 1 |
| 2 | -240.32 | 1.49 | air |  |
| 3 | -16.8 | 1.53 | 1.7432 / 49.3 | element 2 |
| 4 | 34.4 | 2.12 | air | asphere |
| 5 | 109.54 | 2.89 | 1.48749 / 70.2 | element 3 |
| 6 | -16.87 | 0.6 | air |  |
| 7 | 35.91 | 0.9 | 1.84666 / 23.8 | element 4 |
| 8 | 24.86 | 3.46 | 1.48749 / 70.2 | element 5 |
| 9 | -12.3 | 0.7 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -49.74 | 3.71 | 1.60342 / 38 | element 6 |
| 12 | -14.47 | 1.94 | air |  |
| 13 | -13.11 | 1.2 | 1.7725 / 49.6 | element 7 |
| 14 | -44.17 | 2.59 | air |  |
| 15 | -16.41 | 1.3 | 1.7725 / 49.6 | element 8 |
| 16 | -76.97 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.446E-04 | 1.431E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 56.78 | mm | 0.227 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 77.73 | mm | 0.311 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
