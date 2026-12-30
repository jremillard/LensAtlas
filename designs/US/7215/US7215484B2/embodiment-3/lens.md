# Zoom lens, 7 elements, 8.12 to 22.94 mm

- lens: US7215484B2/embodiment-3
- source: US7215484B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.12 to 22.94
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 7 elements and 4
aspheric surfaces. The focal length is 8.12 to 22.94 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 8.12 | not given | not given | 14.982 | 7.397 | 4.518 | 0.636287 |
| 2 | 13.64 | not given | not given | 6.156 | 13.467 | 4.024 | 0.606518 |
| 3 | 22.94 | not given | not given | 1.6 | 23.697 | 1.69 | 0.509503 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.794 | 0.95 | 1.816 / 46.6 | element 1 |
| 2 | 6.764 | 2.4 | air | asphere |
| 3 | 10.97 | 1.76 | 1.84666 / 23.8 | element 2 |
| 4 | 23.614 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 7.702 | 1.5 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -200 | 0.55 | 1.60342 / 38 | element 4 |
| 8 | 5.275 | 2.2 | 1.72916 / 54.7 | element 5 |
| 9 | -37.04 | 0.2 | air |  |
| 10 | 9.27 | 0.6 | 1.71736 / 29.5 | element 6 |
| 11 | 4.352 | d11 | air |  |
| 12 | 26.04 | 1.55 | 1.6935 / 53.2 | element 7, asphere |
| 13 | -47.694 | d13 | air | asphere |
| 14 | infinity | 0.4 | 1.5488 / 67 |  |
| 15 | infinity | 0.39 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -0.00021546 | -3.7573e-06 | -3.4241e-09 | -3.1421e-09 |
| 6 | 0 | -0.00038548 | -3.4542e-06 | -1.3573e-07 | -9.1906e-11 |
| 12 | 0 | 6.8682e-05 | 1.8063e-06 | -5.0041e-07 | -7.4438e-10 |
| 13 | 0 | 7.5954e-05 | 2.0008e-06 | -6.9394e-07 | 4.3396e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.12 | mm | 0.0325 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 13.64 | mm | 0.0546 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 22.94 | mm | 0.0918 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.5 in front of its surface 5. It is surface 5 here, so
  the later surfaces have a number that is higher by one than in the patent.
