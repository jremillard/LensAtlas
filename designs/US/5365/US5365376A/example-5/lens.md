# Zoom lens, 5 elements, 36.2 to 101.5 mm, f/4.6 to 8.8

- lens: US5365376A/example-5
- source: US5365376A
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.5
- f_number: 4.6 to 8.8
- half_field_deg: 30.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5 elements and 3 aspheric
surfaces. The focal length is 36.2 to 101.5 mm at f/4.6 to 8.8, with a half field of 30.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d7 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.6 | 30.9 | 10.23 | 1.42 | 16.66 | 6.537892 |
| 2 | 64.25 | not given | not given | 10.1 | 1.56 | 6.79 | 32.878538 |
| 3 | 101.5 | 8.8 | 12 | 9.92 | 1.73 | 2.06 | 68.196335 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.582 | 1.5 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 15.811 | d2 | air |  |
| 3 | 33.582 | 1.5 | 1.8061 / 41 | element 2, asphere |
| 4 | 18.105 | d4 | air |  |
| 5 | 21.679 | 5 | 1.497 / 81.6 | element 3 |
| 6 | -14.535 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -63.081 | 3.2 | 1.58144 / 40.8 | element 4 |
| 9 | -25.42 | 4.68 | air | asphere |
| 10 | -12.95 | 1.7 | 1.6968 / 55.5 | element 5 |
| 11 | -985.684 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.54915E-05 | -2.37724E-07 | 3.0728E-10 | -1.0668E-11 |
| 3 | 0 | -1.65774E-05 | -1.38823E-07 | 0 | 0 |
| 9 | 0 | -2.58518E-05 | -1.72514E-07 | 6.63195E-10 | -7.0204E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 64.25 | mm | 0.257 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
