# Zoom lens, 9 elements, 35 to 70 mm, f/3.68 to 6.7

- lens: US5069536A/embodiment-1
- source: US5069536A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 3.68 to 6.7
- half_field_deg: 31.7 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Company, Ltd. from the patent "Zoom lens system". It has 9 elements
and one aspheric surface. The focal length is 35 to 70 mm at f/3.68 to 6.7, with a half field of
31.7 to 17.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 35 | 3.68 | 31.7 | 2.815 | 13.905 | 6.002316 |
| 2 | 50 | not given | not given | 10.581 | 6.139 | 21.169193 |
| 3 | 70 | 6.7 | 17.15 | 16.151 | 0.568 | 41.204948 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.153 | 1.7 | 1.80518 / 25.43 | element 1 |
| 2 | 14.505 | 4.5 | 1.8044 / 39.58 | element 2 |
| 3 | 22.776 | d3 | air |  |
| 4 | -36.965 | 1.04 | 1.81554 / 44.36 | element 3 |
| 5 | 158.528 | 0.67 | air |  |
| 6 | 41.637 | 2.32 | 1.68893 / 31.08 | element 4 |
| 7 | -61.703 | 1.41 | air |  |
| 8 | infinity | 2.58 | air | stop |
| 9 | 86.958 | 1.91 | 1.62299 / 58.14 | element 5 |
| 10 | -28.6 | 1.48 | air |  |
| 11 | -11.451 | 1 | 1.58362 / 30.37 | element 6, asphere |
| 12 | 82.885 | 1 | air |  |
| 13 | 516.473 | 3.44 | 1.67003 / 47.25 | element 7 |
| 14 | -11.622 | d14 | air |  |
| 15 | -27.986 | 3.99 | 1.58144 / 40.75 | element 8 |
| 16 | -17.104 | 2.81 | air |  |
| 17 | -16.978 | 1.54 | 1.7725 / 49.66 | element 9 |
| 18 | -430.872 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -9.7451E-05 | -1.8667E-07 | -2.5691E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
