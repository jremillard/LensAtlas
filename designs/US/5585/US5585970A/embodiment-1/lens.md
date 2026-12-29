# Zoom lens, 14 elements, 24.7 to 117.002 mm, f/3.63 to 5.74

- lens: US5585970A/embodiment-1
- source: US5585970A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 117.002
- f_number: 3.63 to 5.74
- half_field_deg: 42.9 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio". It has 14
elements and 2 aspheric surfaces. The focal length is 24.7 to 117.002 mm at f/3.63 to 5.74, with a
half field of 42.9 to 10.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 24.6998 | 3.63 | 42.9 | 32.4458 | 1 | 13.8542 | 38.100053 |
| 2 | 48.9998 | not given | not given | 11.2472 | 9.7032 | 7.4402 | 53.796989 |
| 3 | 117.0017 | 5.74 | 10.3 | 1 | 25.3695 | 1 | 96.032997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -131.6912 | 2 | 1.67 / 57.31 | element 1 |
| 2 | 28.0231 | 1.5 | air | asphere |
| 3 | 41.1438 | 7.9 | 1.80518 / 25.36 | element 2 |
| 4 | -760.3533 | 2 | 1.72916 / 54.66 | element 3 |
| 5 | 35.4254 | d5 | air |  |
| 6 | 40.5115 | 1.3 | 1.84666 / 23.83 | element 4 |
| 7 | 25.2255 | 6.5 | 1.48749 / 70.24 | element 5 |
| 8 | -65.286 | 0.1 | air |  |
| 9 | 32.9756 | 7 | 1.48749 / 70.24 | element 6 |
| 10 | -45.4583 | 1.3 | 1.8061 / 33.27 | element 7 |
| 11 | 325.9241 | 0.1 | air |  |
| 12 | 40.038 | 5 | 1.60562 / 43.92 | element 8 |
| 13 | -511.1512 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -117.9745 | 3 | 1.84666 / 23.83 | element 9 |
| 16 | -24.5271 | 1.1 | 1.5168 / 64.2 | element 10 |
| 17 | 37.525 | 2.5 | air |  |
| 18 | -26.7507 | 1.1 | 1.8475 / 43.04 | element 11 |
| 19 | -289.2668 | d19 | air |  |
| 20 | 90.24 | 5.5 | 1.6516 / 58.44 | element 12 |
| 21 | -30.494 | 0.1 | air | asphere |
| 22 | 54.2164 | 6 | 1.48749 / 70.45 | element 13 |
| 23 | -51.8277 | 1.2 | 1.80518 / 25.46 | element 14 |
| 24 | 341.9931 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.019E-05 | -7.017E-09 | 7.76E-12 | -1.534E-14 |
| 21 | 0 | 8.64E-06 | 2.559E-08 | -5.444E-11 | -6.038E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6998 | mm | 0.0988 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.1001 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 48.9998 | mm | 0.196 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.7971 | mm | 0.215 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 117.0017 | mm | 0.468 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 96.0334 | mm | 0.384 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
