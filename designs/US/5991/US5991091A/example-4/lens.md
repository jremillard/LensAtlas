# Zoom lens, 10 elements, 29.06 to 77.23 mm, f/3.4 to 5.8

- lens: US5991091A/example-4
- source: US5991091A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.06 to 77.23
- f_number: 3.4 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having vibration compensating
function". It has 10 elements and 2 aspheric surfaces. The focal length is 29.06 to 77.23 mm at
f/3.4 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 29.06 | 3.4 | not given | 34.93 | 0.5 | 3 | 38.114181 |
| 2 | 50 | not given | not given | 12.18 | 7.85 | 13.25 | 38.129546 |
| 3 | 77.23 | 5.8 | not given | 1.05 | 20.98 | 23 | 38.16749 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.34 | 1.5 | 1.8061 / 41 | element 1 |
| 2 | 19.73 | 9.09 | air |  |
| 3 | 908.73 | 1.3 | 1.713 / 53.8 | element 2 |
| 4 | 41.87 | 0.2 | air |  |
| 5 | 31.66 | 5.1 | 1.76182 / 26.5 | element 3 |
| 6 | 175.18 | d6 | air |  |
| 7 | 33.01 | 3 | 1.7725 / 49.6 | element 4 |
| 8 | -10140.21 | 0.2 | air |  |
| 9 | 16.64 | 3.5 | 1.8061 / 41 | element 5 |
| 10 | 35.32 | 1.3 | air |  |
| 11 | 69.48 | 2.53 | 1.80518 / 25.4 | element 6 |
| 12 | 12.9 | 3.5 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 65.28 | 3.4 | 1.60562 / 43.7 | element 7 |
| 15 | -22.9 | 1.51 | 1.76182 / 26.5 | element 8 |
| 16 | -52.6 | d16 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | -36.55 | 1.3 | 1.834 / 37.2 | element 9 |
| 19 | -4131.82 | 5.69 | 1.60342 / 38 | element 10 |
| 20 | -24.97 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -0.000003672 | -0.000000006692 | 0.00000000001665 | -0.00000000000009108 |
| 20 | 0 | 0.000005944 | -0.000000005897 | 0.00000000009551 | -0.0000000000001921 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.06 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 77.23 | mm | 0.309 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent marks surfaces 4, 15 and 20 as aspheric and prints coefficients only for 4 and 20.
