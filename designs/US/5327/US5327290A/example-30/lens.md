# Zoom lens, 4 elements, 36.2 to 77.5 mm, f/3.6 to 7.8

- lens: US5327290A/example-30
- source: US5327290A
- example: Example 30, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 77.5
- f_number: 3.6 to 7.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 4 aspheric surfaces. The focal length is 36.2 to 77.5 mm at f/3.6 to 7.8. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36.2 | 3.6 | not given | 13.003 | 9.53221 |
| 2 | 53 | 5.3 | not given | 7.559 | 25.424022 |
| 3 | 77.5 | 7.8 | not given | 3.85 | 48.607409 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.106 | 2.3 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 12.604 | 4.568 | air | asphere |
| 3 | 39.982 | 4.13 | 1.51728 / 69.68 | element 2 |
| 4 | -12.342 | d4 | air | asphere |
| 5 | -42.405 | 3.68 | 1.493 / 58.34 | element 3, asphere |
| 6 | -24.822 | 4.825 | air |  |
| 7 | -10.68 | 1 | 1.6968 / 56.47 | element 4 |
| 8 | -49.657 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.02345 | -3.3474E-04 | -6.0425E-06 | 1.1236E-07 | 5.6836E-09 | -7.5125E-10 | -1.4727E-11 | -2.1764E-12 |
| 2 | 0.1103 | -2.9953E-04 | -5.4132E-06 | 6.4104E-07 | 8.3544E-08 | 6.2675E-09 | -2.0359E-11 | -2.5639E-12 |
| 4 | 0.2965 | 3.4637E-05 | -2.4973E-07 | 8.7763E-08 | 1.7228E-08 | 1.6024E-09 | 2.9245E-12 | -7.0529E-13 |
| 5 | -0.02522 | 8.1649E-05 | -5.9969E-06 | 5.8736E-07 | 4.4158E-08 | -1.8426E-09 | -3.5058E-11 | -1.5637E-12 |

| surface | A11 | A12 |
|---|---|---|
| 1 | -2.6297E-13 | -2.9088E-14 |
| 2 | -2.8984E-13 | -3.0917E-14 |
| 4 | -1.5113E-13 | -2.0952E-14 |
| 5 | 1.9821E-13 | 5.9421E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 30 in text.md |
| f_2 | focal length | position 2 | 53 | mm | 0.212 | printed | lens table of Example 30 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | lens table of Example 30 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
