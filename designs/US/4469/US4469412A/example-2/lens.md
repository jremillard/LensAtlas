# Zoom lens, 8 elements, 1 to 1.893 mm, f/4

- lens: US4469412A/example-2
- source: US4469412A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.893
- f_number: 4
- half_field_deg: 31 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom lens". It has 8 elements and
one aspheric surface. The focal length is 1 to 1.893 mm at f/4, with a half field of 31 to 17.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 1 | 4 | 31 | 1.183 | 1.091756 |
| 2 | 1.393 | 4 | not given | 0.495 | 1.312243 |
| 3 | 1.893 | 4 | 17.6 | 0.034 | 1.591803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.4342 | 0.069 | 1.6223 / 53.2 | element 1 |
| 2 | 0.6506 | 0.215 | air |  |
| 3 | 1.9345 | 0.078 | 1.49171 / 57.4 | element 2 |
| 4 | 1.7857 | 0.003 | air | asphere |
| 5 | 0.9298 | 0.0871 | 1.68893 / 31.1 | element 3 |
| 6 | 1.5693 | d6 | air |  |
| 7 | 1.2556 | 0.077 | 1.6968 / 55.5 | element 4 |
| 8 | -7.5419 | 0.003 | air |  |
| 9 | 0.6695 | 0.073 | 1.60311 / 60.7 | element 5 |
| 10 | 1.3409 | 0.096 | air |  |
| 11 | 0.6362 | 0.073 | 1.51633 / 64.1 | element 6 |
| 12 | 1.798 | 0.041 | air |  |
| 13 | 7.9597 | 0.069 | 1.80518 / 25.4 | element 7 |
| 14 | 0.4573 | 0.187 | air |  |
| 15 | 9.4424 | 0.057 | 1.72825 / 28.5 | element 8 |
| 16 | -1.452 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.3777E-01 | -2.872E-03 | -1.56775E+00 | 4.26359E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.393 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 1.893 | mm | 0.00757 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
