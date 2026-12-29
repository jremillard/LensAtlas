# Zoom lens, 8 elements, 35 to 70 mm, f/4.2 to 6.7

- lens: US5069536A/embodiment-4
- source: US5069536A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.2 to 6.7
- half_field_deg: 31.7 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Company, Ltd. from the patent "Zoom lens system". It has 8 elements
and one aspheric surface. The focal length is 35 to 70 mm at f/4.2 to 6.7, with a half field of 31.7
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

| position | focal length | F-number | half field (deg) | d3 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 35 | 4.2 | 31.7 | 1.677 | 17.547 | 5.998534 |
| 2 | 50 | not given | not given | 10.58 | 8.643 | 20.033932 |
| 3 | 70 | 6.7 | 17.15 | 17.478 | 1.745 | 37.810513 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.239 | 1.7 | 1.80518 / 25.43 | element 1 |
| 2 | 14.9 | 5.3 | 1.79952 / 42.24 | element 2 |
| 3 | 29.045 | d3 | air |  |
| 4 | -24.829 | 1 | 1.7495 / 35.27 | element 3 |
| 5 | 127.336 | 0.67 | air |  |
| 6 | 38.868 | 2.3 | 1.6727 / 32.1 | element 4 |
| 7 | -28.213 | 1.96 | air |  |
| 8 | infinity | 2.22 | air | stop |
| 9 | -137.914 | 1.91 | 1.6223 / 53.2 | element 5 |
| 10 | -23.03 | 1.5 | air |  |
| 11 | -10.61 | 1 | 1.58362 / 30.37 | element 6, asphere |
| 12 | 204.864 | 1 | air |  |
| 13 | -238.928 | 3.47 | 1.68578 / 44 | element 7 |
| 14 | -11.949 | d14 | air |  |
| 15 | -37.672 | 1.7 | 1.6968 / 55.52 | element 8 |
| 16 | 113.816 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -6.5112E-05 | -7.168E-07 | -1.443E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
