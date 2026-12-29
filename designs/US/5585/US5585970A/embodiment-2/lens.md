# Zoom lens, 12 elements, 24.727 to 101.908 mm, f/3.61 to 5.74

- lens: US5585970A/embodiment-2
- source: US5585970A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.727 to 101.908
- f_number: 3.61 to 5.74
- half_field_deg: 42.5 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio". It has 12
elements and 2 aspheric surfaces. The focal length is 24.727 to 101.908 mm at f/3.61 to 5.74, with a
half field of 42.5 to 11.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 24.727 | 3.61 | 42.5 | 56.6702 | 2.5 | 16.2 | 38.001503 |
| 2 | 49.0112 | not given | not given | 18.6 | 7.496 | 7.9 | 57.333285 |
| 3 | 101.9078 | 5.74 | 11.95 | 2 | 8.6983 | 2 | 107.590281 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.0814 | 2 | 1.80411 / 46.53 | element 1 |
| 2 | 26.803 | 9.6 | air |  |
| 3 | -408.8541 | 2 | 1.48749 / 70.45 | element 2, asphere |
| 4 | 45.051 | 0.4 | air |  |
| 5 | 37.6455 | 4.4 | 1.86074 / 23.01 | element 3 |
| 6 | 70.4556 | d6 | air |  |
| 7 | 79.5627 | 2.4 | 1.48749 / 70.45 | element 4 |
| 8 | -15685.195 | 0.1 | air |  |
| 9 | 72.059 | 3.9 | 1.48749 / 70.45 | element 5 |
| 10 | -72.059 | 0.1 | air |  |
| 11 | 26.6245 | 5.7 | 1.48749 / 70.45 | element 6 |
| 12 | -68.6946 | 1.1 | 1.86074 / 23.01 | element 7 |
| 13 | 648.6916 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -133.8865 | 2.9 | 1.86074 / 23.01 | element 8 |
| 16 | -29.4116 | 1 | 1.58144 / 40.75 | element 9 |
| 17 | 70.394 | 1.3 | air |  |
| 18 | -100.1752 | 1.1 | 1.80454 / 39.61 | element 10 |
| 19 | 100.1754 | d19 | air |  |
| 20 | 137.3857 | 1.2 | 1.86074 / 23.01 | element 11, asphere |
| 21 | 55.6664 | 4 | 1.6228 / 57.03 | element 12 |
| 22 | -55.6663 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.523E-06 | 3.865E-09 | -7.973E-12 | 1.805E-14 |
| 20 | 0 | -9.256E-06 | -5.305E-09 | -1.131E-10 | 3.622E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.727 | mm | 0.0989 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.0015 | mm | 0.152 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 49.0112 | mm | 0.196 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.3333 | mm | 0.229 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.9078 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 107.5903 | mm | 0.43 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
