# Zoom lens, 4 elements, 29 to 49 mm, f/4.1 to 7

- lens: US5327290A/example-41
- source: US5327290A
- example: Example 41, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 49
- f_number: 4.1 to 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 3 aspheric surfaces. The focal length is 29 to 49 mm at f/4.1 to 7. The table
gives 3 positions.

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
| 1 | 29 | 4.1 | not given | 10.946 | 6.592106 |
| 2 | 37.7 | 5.4 | not given | 7.245 | 15.530729 |
| 3 | 49 | 7 | not given | 4.4 | 27.140712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.285 | 2.9 | 1.84666 / 23.82 | element 1, asphere |
| 2 | -169.157 | 2 | air | asphere |
| 3 | 381.781 | 5.8 | 1.5168 / 64.2 | element 2 |
| 4 | -9.224 | d4 | air |  |
| 5 | -74.315 | 2.8 | 1.4914 / 57.82 | element 3, asphere |
| 6 | -75.238 | 6.4 | air |  |
| 7 | -9.686 | 1.1 | 1.744 / 44.93 | element 4 |
| 8 | -24.664 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.0011 | -1.0884E-06 | 3.0799E-07 | 1.7353E-09 |
| 2 | -0.63918 | 2.4372E-04 | -4.1879E-07 | 1.6047E-07 |
| 5 | -3.2153 | 9.6871E-05 | 2.2152E-07 | 4.7779E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 41 in text.md |
| f_2 | focal length | position 2 | 37.7 | mm | 0.151 | printed | lens table of Example 41 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Example 41 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
