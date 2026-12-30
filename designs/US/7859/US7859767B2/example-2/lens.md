# Zoom lens, 18 elements, 35.07 to 69.54 mm, f/2.88

- lens: US7859767B2/example-2
- source: US7859767B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.07 to 69.54
- f_number: 2.88
- half_field_deg: 31.65 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging device having the
same". It has 18 elements and 3 aspheric surfaces. The focal length is 35.07 to 69.54 mm at f/2.88,
with a half field of 31.65 to 17.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 35.07 | 2.88 | 31.65 | 6.42 | 20.65 | 2 | 3.65 | 9.44 | 37.998204 |
| 2 | 51.16 | 2.88 | not given | 26.11 | 9.45 | 4.45 | 3.65 | 6.99 | 41.590167 |
| 3 | 69.54 | 2.88 | 17.3 | 42.66 | 2.88 | 5.4 | 3.65 | 6.04 | 46.390755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 438.34026 | 3.04 | 1.84666 / 23.9 | element 1 |
| 2 | 129.36146 | 7.11 | 1.60311 / 60.6 | element 2 |
| 3 | 5118.03005 | 0.24 | air |  |
| 4 | 63.29385 | 7.29 | 1.713 / 53.9 | element 3 |
| 5 | 121.60118 | d5 | air |  |
| 6 | 101.39759 | 2 | 1.804 / 46.6 | element 4, asphere |
| 7 | 20.34457 | 8.49 | air |  |
| 8 | -73.11765 | 1.6 | 1.83481 / 42.7 | element 5 |
| 9 | 63.24341 | 0.24 | air |  |
| 10 | 40.44074 | 7.63 | 1.834 / 37.2 | element 6 |
| 11 | -45.98531 | 2.38 | air |  |
| 12 | -28.91585 | 1.44 | 1.804 / 46.6 | element 7 |
| 13 | 303.21782 | 3.35 | 1.80518 / 25.4 | element 8 |
| 14 | -79.18958 | d14 | air |  |
| 15 | 46.68149 | 5.44 | 1.60311 / 60.6 | element 9 |
| 16 | -81.11188 | 1.5 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 57.36112 | 7.89 | 1.58913 / 61.1 | element 10, asphere |
| 19 | -29.10794 | 2.1 | 1.84666 / 23.9 | element 11 |
| 20 | -49.22506 | d20 | air |  |
| 21 | -82.59598 | 1.91 | 1.804 / 46.6 | element 12 |
| 22 | -44.56176 | 1.28 | 1.65412 / 39.7 | element 13 |
| 23 | 37.00583 | d23 | air |  |
| 24 | -31.88183 | 1.92 | 1.48749 / 70.2 | element 14 |
| 25 | -71.9258 | 2.49 | 1.84666 / 23.9 | element 15 |
| 26 | -42.18896 | d26 | air |  |
| 27 | 190.4402 | 5.89 | 1.497 / 81.5 | element 16, asphere |
| 28 | -32.64803 | 0.25 | air |  |
| 29 | 55.16783 | 7.53 | 1.497 / 81.5 | element 17 |
| 30 | -32.73903 | 2 | 1.65412 / 39.7 | element 18 |
| 31 | 56.7952 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.01143E-06 | 2.1033E-09 | -5.60268E-12 | 1.20587E-14 |
| 18 | 0 | -5.67052E-06 | -6.41421E-09 | -2.40698E-12 | -6.70496E-15 |
| 27 | 0 | -4.96342E-06 | 7.47689E-09 | -4.0246E-11 | 9.54123E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.07 | mm | 0.14 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 51.16 | mm | 0.205 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 69.54 | mm | 0.278 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected: d20 at position 2.** The patent prints 9.44, a copy of d26 at position 1. This file
  has 4.45: d20 + d23 + d26 is 15.09 at the other positions, and only 4.45 gives the printed focal
  length 51.16.
- The patent prints the spaces also for an object at 0.5 m: d5 = 2.31, 20.87, 36.03; d14 = 24.76094,
  14.68, 9.51; d23 = 8.65; d26 = 4.44, 1.99, 1.04. The reference point of the 0.5 m is not said.
  This file has the values for infinity.
- The field of position 2 is not printed.
