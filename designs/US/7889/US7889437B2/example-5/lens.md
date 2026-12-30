# Zoom lens, 13 elements, 1 to 20.5 mm, f/2.87 to 5.74

- lens: US7889437B2/example-5
- source: US7889437B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 20.5
- f_number: 2.87 to 5.74
- half_field_deg: 37.7 to 2.1
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
zoom lens". It has 13 elements and one aspheric surface. The focal length is 1 to 20.5 mm at f/2.87
to 5.74, with a half field of 37.7 to 2.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 37.7 | 0.17 | 3.98 | 1.55 | 1.08 | 1.51 | 0.345323 |
| 2 | not given | not given | not given | 5.83 | 0.49 | 0.24 | 2.38 | 3.01 | 0.357127 |
| 3 | 20.5 | 5.74 | 2.095 | 7.01 | 0.26 | 0.21 | 5.72 | 0.79 | 0.361783 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.689 | 0.33 | 1.8061 / 33.3 | element 1 |
| 2 | 5.772 | 1.02 | 1.496999 / 81.5 | element 2 |
| 3 | 286.543 | 0.03 | air |  |
| 4 | 6.59 | 0.76 | 1.691002 / 54.8 | element 3 |
| 5 | 57.149 | d5 | air |  |
| 6 | 12.921 | 0.18 | 1.882997 / 40.8 | element 4 |
| 7 | 1.829 | 0.44 | air |  |
| 8 | 6.079 | 0.15 | 1.834807 / 42.7 | element 5 |
| 9 | 1.881 | 0.58 | air |  |
| 10 | -4.38 | 0.14 | 1.8061 / 33.3 | element 6 |
| 11 | 40.602 | 0.02 | air |  |
| 12 | 4.014 | 0.28 | 1.92286 / 18.9 | element 7 |
| 13 | -13.918 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 1.821 | 0.62 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -19.233 | 0.55 | air |  |
| 17 | 18.158 | 0.21 | 1.60562 / 43.7 | element 9 |
| 18 | 2.016 | 0.05 | air |  |
| 19 | 3.308 | 0.12 | 2.0033 / 28.3 | element 10 |
| 20 | 1.299 | 0.39 | 1.712995 / 53.9 | element 11 |
| 21 | -13.296 | d21 | air |  |
| 22 | 3.503 | 0.41 | 1.754998 / 52.3 | element 12 |
| 23 | -4.582 | 0.1 | 1.834 / 37.2 | element 13 |
| 24 | 274.04 | d24 | air |  |
| 25 | infinity | 0.14 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.307164 | -1.04243E-02 | 3.0076E-03 | -9.93328E-03 | 7.79403E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 20.5 | mm | 0.082 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
