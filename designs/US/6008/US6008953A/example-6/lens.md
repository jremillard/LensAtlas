# Zoom lens, 6 elements, 29.72 to 84.4 mm, f/4.6 to 10.14

- lens: US6008953A/example-6
- source: US6008953A
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.72 to 84.4
- f_number: 4.6 to 10.14
- half_field_deg: 36.05 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 2 aspheric
surfaces. The focal length is 29.72 to 84.4 mm at f/4.6 to 10.14, with a half field of 36.05 to 14.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 29.72 | 4.6 | 36.05 | 12.98 | 7.354208 |
| 2 | 60.05 | not given | not given | 4.49 | 38.186693 |
| 3 | 84.4 | 10.14 | 14.4 | 2.09 | 62.934384 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.644 | 1.88 | 1.72782 / 40.6 | element 1 |
| 2 | 626.012 | 0.54 | air | asphere |
| 3 | -168.909 | 4.81 | 1.48749 / 70.2 | element 2 |
| 4 | -12.198 | 1.5 | 1.882997 / 40.8 | element 3 |
| 5 | -16.591 | 0.95 | air |  |
| 6 | -80.783 | 3.09 | 1.48749 / 70.2 | element 4 |
| 7 | -11.28 | 0.75 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -53.451 | 2.99 | 1.72782 / 40.6 | element 5 |
| 10 | -22.639 | 3.74 | air | asphere |
| 11 | -10.531 | 2.13 | 1.804 / 46.6 | element 6 |
| 12 | -90.846 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.8184E-04 | 1.86655E-06 | -1.22958E-08 | 1.03601E-09 |
| 10 | 4.39926 | -8.67175E-06 | 4.07873E-07 | -1.23457E-08 | 1.1979E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.72 | mm | 0.119 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 60.05 | mm | 0.24 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 84.4 | mm | 0.338 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
