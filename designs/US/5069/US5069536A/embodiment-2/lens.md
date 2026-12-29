# Zoom lens, 9 elements, 35 to 70 mm, f/3.8 to 6.7

- lens: US5069536A/embodiment-2
- source: US5069536A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 3.8 to 6.7
- half_field_deg: 31.7 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Company, Ltd. from the patent "Zoom lens system". It has 9 elements
and 2 aspheric surfaces. The focal length is 35 to 70 mm at f/3.8 to 6.7, with a half field of 31.7
to 17.15 degrees. The table gives 3 positions.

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
| 1 | 35 | 3.8 | 31.7 | 2.949 | 12.798 | 6.201349 |
| 2 | 50 | not given | not given | 9.978 | 5.769 | 20.197695 |
| 3 | 70 | 6.7 | 17.15 | 15.108 | 0.639 | 38.585899 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.703 | 1.7 | 1.84666 / 23.78 | element 1 |
| 2 | 14.65 | 3.5 | 1.72916 / 54.68 | element 2 |
| 3 | 21.51 | d3 | air |  |
| 4 | -35.261 | 1.01 | 1.7725 / 49.66 | element 3 |
| 5 | 328.761 | 0.67 | air |  |
| 6 | 35.471 | 2.32 | 1.58362 / 30.37 | element 4, asphere |
| 7 | -279.914 | 1 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 293.395 | 1.95 | 1.65844 / 50.86 | element 5 |
| 10 | -17.953 | 1.48 | air |  |
| 11 | -13.28 | 1 | 1.58362 / 30.37 | element 6, asphere |
| 12 | 34.499 | 0.5 | air |  |
| 13 | 70.27 | 4.04 | 1.68578 / 44 | element 7 |
| 14 | -14.048 | d14 | air |  |
| 15 | -19.01 | 2.99 | 1.5927 / 35.29 | element 8 |
| 16 | -15.143 | 3.3 | air |  |
| 17 | -17.505 | 1.49 | 1.72 / 50.25 | element 9 |
| 18 | -1019.318 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -6.2216E-05 | -2.5699E-08 | -8.8869E-09 |
| 11 | 0 | -1.1551E-05 | -7.6535E-07 | 2.2557E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
