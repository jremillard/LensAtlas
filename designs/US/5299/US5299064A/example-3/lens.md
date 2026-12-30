# Zoom lens, 10 elements, 1 to 9.53 mm, f/2.05 to 2.88

- lens: US5299064A/example-3
- source: US5299064A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.53
- f_number: 2.05 to 2.88
- half_field_deg: 28.05 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 3 aspheric surfaces. The focal length is 1 to 9.53 mm at f/2.05 to 2.88, with a half
field of 28.05 to 3.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 28.05 | 0.18 | 2.86 | 0.87 | 0.53 | 0.322751 |
| 2 | 3.29 | not given | not given | 1.84 | 1.2 | 0.23 | 1.17 | 0.322922 |
| 3 | 9.53 | 2.88 | 3.2 | 2.81 | 0.23 | 0.72 | 0.68 | 0.325467 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.7609 | 0.1667 | 1.80518 / 25.4 | element 1 |
| 2 | 3.465 | 0.7 | 1.51633 / 64.1 | element 2 |
| 3 | -11.923 | 0.025 | air |  |
| 4 | 3.3579 | 0.4833 | 1.804 / 46.6 | element 3 |
| 5 | 16.7964 | d5 | air |  |
| 6 | -20.0341 | 0.0833 | 1.883 / 40.8 | element 4 |
| 7 | 0.9854 | 0.325 | air |  |
| 8 | -1.3991 | 0.0833 | 1.51633 / 64.1 | element 5 |
| 9 | 1.2929 | 0.3333 | 1.80518 / 25.4 | element 6 |
| 10 | -29.4646 | d10 | air |  |
| 11 | infinity | 0.17 | air | stop |
| 12 | 1.4549 | 0.5 | 1.60311 / 60.7 | element 7, asphere |
| 13 | -2002.8352 | d13 | air |  |
| 14 | 2.411 | 0.0833 | 1.84666 / 23.8 | element 8 |
| 15 | 1.0944 | 0.0417 | air |  |
| 16 | 1.1801 | 0.5167 | 1.6228 / 57.1 | element 9 |
| 17 | -3.9983 | d17 | air | asphere |
| 18 | -13.3299 | 0.0833 | 1.78472 / 25.7 | element 10 |
| 19 | 4.2377 | 0.5 | air | asphere |
| 20 | infinity | 0.9333 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -4.0712E-02 | -1.0583E-02 | -3.7825E-03 |
| 17 | 0 | 3.4487E-02 | -2.3943E-02 | -1.0809E-02 |
| 19 | 0 | 3.236E-02 | 4.1248E-01 | -7.2591E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 3.29 | mm | 0.0132 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 9.53 | mm | 0.0381 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
