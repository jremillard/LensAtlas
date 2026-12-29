# Zoom lens, 7 elements, 1 to 2.49 mm, f/2.53 to 4.04

- lens: US6308011B1/example-10
- source: US6308011B1
- example: Example 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.49
- f_number: 2.53 to 4.04
- half_field_deg: 36.66 to 16.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 7 elements and 3 aspheric surfaces. The focal length is 1 to 2.49 mm at f/2.53 to
4.04, with a half field of 36.66 to 16.61 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.53 | 36.655 | 3.02 | 0.92 | 0.245518 |
| 2 | 1.96 | not given | not given | 1.12 | 2.53 | 0.138011 |
| 3 | 2.49 | 4.04 | 16.61 | 0.69 | 3.38 | 0.084298 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9611 | 0.2729 | 1.6779 / 55.3 | element 1 |
| 2 | 1.4241 | 0.4217 | air | asphere |
| 3 | 5.5014 | 0.1488 | 1.7725 / 49.6 | element 2 |
| 4 | 1.4666 | 0.3324 | air |  |
| 5 | 1.9844 | 0.4465 | 1.84666 / 23.8 | element 3 |
| 6 | 4.9611 | d6 | air |  |
| 7 | infinity | 0.0992 | air | stop |
| 8 | 1.227 | 0.4217 | 1.834 / 37.2 | element 4 |
| 9 | 7.9693 | 0.058 | air |  |
| 10 | -4.8969 | 0.3969 | 1.80518 / 25.4 | element 5 |
| 11 | 1.0982 | 0.0509 | air |  |
| 12 | 1.6085 | 0.3721 | 1.6935 / 53.2 | element 6 |
| 13 | -2.9553 | d13 | air | asphere |
| 14 | 3.0851 | 0.3721 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -24.8055 | 0.4961 | air |  |
| 16 | infinity | 0.8682 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.38413E-02 | 5.71643E-03 | -3.22625E-02 | 1.91194E-02 | -6.99028E-03 |
| 13 | 0 | 3.53749E-02 | 1.52097E-02 | -2.84025E-02 | -3.44719E-02 | -9.29317E-04 |
| 14 | 0 | -5.8007E-03 | -4.76824E-03 | 1.13959E-02 | -7.15811E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 1.96 | mm | 0.00784 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 2.49 | mm | 0.00996 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
