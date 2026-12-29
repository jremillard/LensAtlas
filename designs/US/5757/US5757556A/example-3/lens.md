# Zoom lens, 6 elements, 32.5 to 65 mm, f/4 to 8

- lens: US5757556A/example-3
- source: US5757556A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.5 to 65
- f_number: 4 to 8
- half_field_deg: 33.65 to 18.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 2 aspheric
surfaces. The focal length is 32.5 to 65 mm at f/4 to 8, with a half field of 33.65 to 18.4 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.74 behind surface 4, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 32.5 | 4 | 33.65 | 8.61 | 9.480008 |
| 2 | 47.22 | not given | not given | 3.94 | 23.820043 |
| 3 | 65 | 8 | 18.4 | 1.11 | 41.231233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.45 | 1.5 | 1.548141 / 45.8 | element 1 |
| 2 | 15.81 | 0.67 | air |  |
| 3 | -236.05 | 1.06 | 1.658296 / 57.3 | element 2 |
| 4 | 95.24 | 3.48 | air | asphere |
| 5 | 75.34 | 1.12 | 1.846659 / 23.8 | element 3 |
| 6 | 21.5 | 0.94 | air |  |
| 7 | 24.95 | 4.42 | 1.622799 / 57.1 | element 4 |
| 8 | -12.65 | d8 | air |  |
| 9 | -33.58 | 2.5 | 1.68893 / 31.1 | element 5 |
| 10 | -21.9 | 4.87 | air | asphere |
| 11 | -10.29 | 1.44 | 1.693501 / 53.2 | element 6 |
| 12 | -91.75 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.525E-04 | 7.046E-07 | 2.937E-08 | 0 |
| 10 | 0 | -4.656E-05 | -1.927E-08 | -4.801E-09 | 8.458E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.5 | mm | 0.13 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 47.22 | mm | 0.189 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 65 | mm | 0.26 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the stop between the front and the rear part of the first lens group, that is
  between surfaces 4 and 5
