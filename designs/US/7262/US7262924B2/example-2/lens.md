# Zoom lens, 5 elements, 6.59 to 18.64 mm, f/2.94 to 4.61

- lens: US7262924B2/example-2
- source: US7262924B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 6.59 to 18.64
- f_number: 2.94 to 4.61
- half_field_deg: 28.3 to 10.8
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 5 elements and 7 aspheric surfaces. The focal length is 6.59 to 18.64 mm
at f/2.94 to 4.61, with a half field of 28.3 to 10.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 6.59 | 2.94 | 28.3 | 13.47 | 8.15 | 0.92 | 0.997514 |
| 2 | not given | not given | not given | 3.52 | 8.91 | 4.79 | 0.997771 |
| 3 | 18.64 | 4.61 | 10.8 | 0.89 | 11.7 | 6.64 | 0.991091 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.362 | 0.6 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 13.69 | 0.35 | 1.69591 / 17.7 | element 2, asphere |
| 3 | 20.719 | d3 | air | asphere |
| 4 | infinity | 0.15 | air | stop |
| 5 | 5.061 | 2.5 | 1.762 / 40.1 | element 3, asphere |
| 6 | -2.375 | 0.5 | 1.69895 / 30.1 | element 4, asphere |
| 7 | 7.763 | d7 | air | asphere |
| 8 | 10.445 | 1.4 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 16.994 | d9 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | d11 | air | to the image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.38931 | 4.37755E-04 | 1.92683E-06 | 6.33555E-09 |
| 2 | -3.79455 | 3.26079E-04 | -1.97275E-06 | 0 |
| 3 | -0.26761 | 1.6469E-04 | 4.35733E-06 | 0 |
| 5 | 0.0180938 | 1.20823E-05 | 2.40546E-05 | 0 |
| 6 | -2.46679 | -3.36766E-03 | 3.18762E-04 | 0 |
| 7 | 1.69997 | 1.40072E-03 | 2.56727E-04 | 0 |
| 8 | 0 | 8.51454E-05 | 3.35662E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.59 | mm | 0.0264 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 18.64 | mm | 0.0746 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
