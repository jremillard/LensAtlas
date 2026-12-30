# Zoom lens, 5 elements, 6.591 to 18.651 mm, f/3.26 to 5.04

- lens: US7262924B2/example-1
- source: US7262924B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 6.591 to 18.651
- f_number: 3.26 to 5.04
- half_field_deg: 28.3 to 10.8
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 5 elements and 6 aspheric surfaces. The focal length is 6.591 to 18.651
mm at f/3.26 to 5.04, with a half field of 28.3 to 10.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 6.591 | 3.26 | 28.3 | 12.04 | 5.23 | 4.22 | 1.001892 |
| 2 | not given | not given | not given | 4.35 | 6.65 | 8.11 | 1.010362 |
| 3 | 18.651 | 5.04 | 10.8 | 0.89 | 6.53 | 13.55 | 0.996846 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.116 | 0.7 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 10.415 | 0.3 | 1.63555 / 22.7 | element 2, asphere |
| 3 | 17.645 | d3 | air | asphere |
| 4 | infinity | -0.4 | air | stop |
| 5 | 4.038 | 1.8 | 1.801 / 35 | element 3, asphere |
| 6 | -20.533 | 0.2 | air |  |
| 7 | 42.45 | 0.5 | 1.92286 / 18.9 | element 4 |
| 8 | 4.349 | d8 | air | asphere |
| 9 | 70.951 | 1.3 | 1.7725 / 49.6 | element 5, asphere |
| 10 | -15.868 | d10 | air |  |
| 11 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -2.4547 | 2.40366E-04 | -2.00042E-07 |
| 2 | 2.04972 | -8.55954E-05 | 1.27083E-05 |
| 3 | 10.3182 | 1.37505E-04 | 6.12849E-06 |
| 5 | -2.88269 | 5.09961E-03 | -1.22449E-04 |
| 8 | -3.1101 | 8.60077E-03 | 2.82336E-04 |
| 9 | 0 | 2.78356E-04 | -1.41086E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.591 | mm | 0.0264 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 18.651 | mm | 0.0746 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
