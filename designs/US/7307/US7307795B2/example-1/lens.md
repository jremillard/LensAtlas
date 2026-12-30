# Zoom lens, 6 elements, 5.95 to 17.06 mm, f/2.84 to 5.05

- lens: US7307795B2/example-1
- source: US7307795B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 17.06
- f_number: 2.84 to 5.05
- half_field_deg: 30.8 to 11.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.95 to 17.06 mm at f/2.84
to 5.05, with a half field of 30.8 to 11.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.84 | 30.8 | 11.7 | 4.57 | 2.5 | 1.004192 |
| 2 | 14.51 | not given | not given | 2.04 | 13.54 | 1.19 | 1.021164 |
| 3 | 17.06 | 5.05 | 11.75 | 0.91 | 15.74 | 1.15 | 1.031712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.62 | 1.2 | 1.882997 / 40.8 | element 1, asphere |
| 2 | 4.71 | 1.3 | air | asphere |
| 3 | 6.882 | 1.95 | 1.84666 / 23.9 | element 2 |
| 4 | 15.357 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.031 | 1.7 | 1.882997 / 40.8 | element 3, asphere |
| 7 | 14.306 | 0.6 | 1.808095 / 22.8 | element 4 |
| 8 | 3.293 | 0.63 | air |  |
| 9 | 12.095 | 1.3 | 1.696797 / 55.5 | element 5 |
| 10 | -16.863 | d10 | air |  |
| 11 | 20.17 | 1.3 | 1.696797 / 55.5 | element 6 |
| 12 | -73.163 | d12 | air |  |
| 13 | infinity | 1.9 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.6168E-04 | -2.27651E-06 | 2.40573E-08 |
| 2 | -1.59793 | 1.58635E-03 | 9.56045E-07 | 2.10463E-07 |
| 6 | -0.287748 | -7.69444E-05 | -1.29351E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.51 | mm | 0.058 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.06 | mm | 0.0682 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
