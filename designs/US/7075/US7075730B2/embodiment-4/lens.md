# Zoom lens, 12 elements, 10.3 to 21.4 mm, f/3.5 to 4.6

- lens: US7075730B2/embodiment-4
- source: US7075730B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 21.4
- f_number: 3.5 to 4.6
- half_field_deg: 52.9 to 32.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 10.3 to 21.4 mm
at f/3.5 to 4.6, with a half field of 52.9 to 32.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 52.9 | 25.13 | 1.38 | 9.6 | 36.512705 |
| 2 | 16.1 | not given | not given | 11.61 | 6.93 | 4.05 | 45.602441 |
| 3 | 21.4 | 4.6 | 32.55 | 5.8 | 10.3 | 0.68 | 54.686982 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12522.667 | 3.6 | 1.583126 / 59.4 | element 1, asphere |
| 2 | 18.218 | 13.86 | air |  |
| 3 | -91.16 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 18.899 | 0.16 | 1.52421 / 51.4 | element 3 |
| 5 | 18.224 | 1.61 | air | asphere |
| 6 | 21.501 | 5.2 | 1.805181 / 25.4 | element 4 |
| 7 | 88.24 | d7 | air |  |
| 8 | 117.682 | 0.95 | 1.834807 / 42.7 | element 5 |
| 9 | 15.679 | 2.8 | 1.51633 / 64.1 | element 6 |
| 10 | -74.239 | 0.88 | air |  |
| 11 | infinity | 1.68 | air | stop |
| 12 | 29.025 | 2.8 | 1.517417 / 52.4 | element 7 |
| 13 | -38.262 | d13 | air |  |
| 14 | -26.597 | 0.92 | 1.772499 / 49.6 | element 8 |
| 15 | 53.111 | 0.2 | air |  |
| 16 | 32.774 | 5.24 | 1.72825 / 28.5 | element 9 |
| 17 | -130.858 | d17 | air |  |
| 18 | 18.247 | 6.49 | 1.43875 / 95 | element 10 |
| 19 | -52.394 | 0.15 | air |  |
| 20 | 137.851 | 1 | 1.834 / 37.2 | element 11 |
| 21 | 13.762 | 7.5 | 1.48749 / 70.2 | element 12 |
| 22 | -30.485 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.33683E-05 | -4.36269E-08 | 7.0892E-11 | -6.68556E-14 | 2.91205E-17 |
| 5 | 0 | 3.33261E-06 | -1.22229E-07 | 7.17771E-11 | 5.26933E-13 | -1.48671E-15 |
| 22 | 0 | 3.27834E-05 | 1.85266E-07 | -2.51524E-11 | -6.39785E-12 | 9.28438E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 16.1 | mm | 0.0644 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 21.4 | mm | 0.0856 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
