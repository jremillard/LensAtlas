# Zoom lens, 18 elements, 4.4 to 59.78 mm, f/1.66

- lens: US6985303B2/embodiment-6
- source: US6985303B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 59.78
- f_number: 1.66
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Rear focus zoom lens". It has 18 elements and
one aspheric surface. The focal length is 4.4 to 59.78 mm at f/1.66, with a half field of 36.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 1.66 | 36.2 | 0.78 | 56.54 | 2.05 | 8.255684 |
| 2 | 17.58 | 1.66 | not given | 22.35 | 27.94 | 9.07 | 8.25387 |
| 3 | 59.78 | 1.66 | not given | 31.21 | 9.09 | 19.06 | 8.246652 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 326.35 | 1.8 | 1.8466 / 23.9 | element 1 |
| 2 | 45.49 | 4.18 | air |  |
| 3 | 100.04 | 6.53 | 1.603 / 65.4 | element 2 |
| 4 | -100.04 | 0.1 | air |  |
| 5 | 39.38 | 7.19 | 1.7725 / 49.6 | element 3 |
| 6 | -556.54 | d6 | air |  |
| 7 | 68.04 | 0.8 | 1.8348 / 42.7 | element 4 |
| 8 | 15.6 | 2.57 | air |  |
| 9 | -87.36 | 0.8 | 1.8348 / 42.7 | element 5 |
| 10 | 45.64 | 2.01 | air |  |
| 11 | -20.62 | 0.8 | 1.8348 / 42.7 | element 6 |
| 12 | 11.38 | 5.29 | 1.80517 / 25.4 | element 7 |
| 13 | -62.62 | d13 | air |  |
| 14 | infinity | 2.1 | air | stop |
| 15 | -65.14 | 6.97 | 1.71299 / 53.8 | element 8 |
| 16 | -13.16 | 1 | 1.8466 / 23.9 | element 9 |
| 17 | -23.68 | 0.1 | air |  |
| 18 | 42.28 | 2.85 | 1.816 / 46.6 | element 10 |
| 19 | -137.18 | d19 | air |  |
| 20 | -33.25 | 0.81 | 1.804 / 46.6 | element 11 |
| 21 | 11.39 | 5.64 | 1.8466 / 23.9 | element 12 |
| 22 | 86.8 | 8.73 | air |  |
| 23 | -70.53 | 2.13 | 1.8348 / 42.7 | element 13 |
| 24 | 70.53 | 1 | air |  |
| 25 | 23.85 | 1 | 1.8348 / 42.7 | element 14 |
| 26 | 12.97 | 8.04 | 1.56732 / 42.8 | element 15 |
| 27 | -42.93 | 0.5 | air |  |
| 28 | 57.47 | 1 | 1.8466 / 23.9 | element 16 |
| 29 | 13.24 | 6.05 | 1.62041 / 60.3 | element 17 |
| 30 | -58.24 | 0.1 | air |  |
| 31 | 136.88 | 3.61 | 1.497 / 81.3 | element 18, asphere |
| 32 | -26.32 | 0 | air |  |
| 33 | infinity | 21 | 1.70154 / 41.1 |  |
| 34 | infinity | 6.75 | 1.51633 / 64 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 31 | 0 | -2.0478E-06 | 1.4135E-07 | -2.1168E-10 | 9.4777E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 17.58 | mm | 0.0703 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 59.78 | mm | 0.239 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
