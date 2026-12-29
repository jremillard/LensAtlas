# Zoom lens, 9 elements, 35 to 70 mm, f/3.8 to 6.7

- lens: US5069536A/embodiment-5
- source: US5069536A
- example: Embodiment 5, in text.md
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
| 1 | 35 | 3.8 | 31.7 | 2.803 | 14.239 | 5.998236 |
| 2 | 50 | not given | not given | 10.732 | 6.31 | 20.964819 |
| 3 | 70 | 6.7 | 17.15 | 16.485 | 0.557 | 40.664564 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.313 | 1.7 | 1.80518 / 25.43 | element 1 |
| 2 | 15.442 | 3.5 | 1.7725 / 49.66 | element 2 |
| 3 | 21.981 | d3 | air |  |
| 4 | -33.275 | 1.04 | 1.744 / 44.73 | element 3 |
| 5 | 318.078 | 0.7 | air |  |
| 6 | 28.185 | 2.3 | 1.74077 / 27.79 | element 4 |
| 7 | 118.558 | 1 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 46.27 | 1.91 | 1.49216 / 57.5 | element 5 |
| 10 | -20.055 | 1.37 | air | asphere |
| 11 | -11.809 | 1 | 1.58362 / 30.37 | element 6 |
| 12 | 79.242 | 1 | air | asphere |
| 13 | 274.167 | 3.61 | 1.757 / 47.87 | element 7 |
| 14 | -14.278 | d14 | air |  |
| 15 | -24.661 | 3.05 | 1.61659 / 36.63 | element 8 |
| 16 | -17.147 | 3.24 | air |  |
| 17 | -17.341 | 1.5 | 1.726 / 53.56 | element 9 |
| 18 | -752.222 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 3.2739E-06 | 9.9758E-07 | -1.4751E-08 |
| 12 | 0 | 5.4808E-05 | -5.0322E-07 | 5.2177E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
