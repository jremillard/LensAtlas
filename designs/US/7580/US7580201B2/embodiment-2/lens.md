# Zoom lens, 10 elements, 8.09 to 31.28 mm

- lens: US7580201B2/embodiment-2
- source: US7580201B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.09 to 31.28
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asia Optical Co., Inc from the patent "Zoom lens system". It has 10 elements and 3
aspheric surfaces. The focal length is 8.09 to 31.28 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.09 | not given | not given | 0.965 | 16.0326 | 4.6212 | 3.3118 | 4.336711 |
| 2 | 16.05 | not given | not given | 10.507 | 6.69 | 1.14 | 6.7124 | 5.283799 |
| 3 | 31.28 | not given | not given | 19.652 | 0.8 | 1 | 14.408 | 3.738216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.785 | 5.99 | 1.4875 / 70.23 | element 1 |
| 2 | -112.994 | 0.482 | air |  |
| 3 | -73.675 | 1.1 | 1.8466 / 23.78 | element 2 |
| 4 | -102.5261 | d4 | air |  |
| 5 | 250.1909 | 2.3 | 1.5855 / 29.9 | element 3, asphere |
| 6 | 8.1606 | 6.012 | air |  |
| 7 | -18.5408 | 2.4 | 1.4875 / 70.23 | element 4 |
| 8 | 15.87 | 4.747 | 1.8052 / 25.43 | element 5 |
| 9 | -188.8243 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 12.2297 | 0.08 | 1.52 / 52 | element 6, asphere |
| 12 | 11.5217 | 5.3 | 1.5688 / 56.36 | element 7 |
| 13 | -21.0762 | 0.1 | air |  |
| 14 | 13.117 | 4.171 | 1.7432 / 49.3 | element 8 |
| 15 | -52.5876 | 1.279 | 1.8466 / 23.8 | element 9 |
| 16 | 6.9 | d16 | air |  |
| 17 | 10.4217 | 4.8 | 1.5247 / 56.2 | element 10, asphere |
| 18 | 361.2205 | 0 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 3.6868E-05 | -1.3882E-07 | 0 | 0 |
| 11 | 0 | -1.57E-04 | 9.7583E-07 | -4.1163E-08 | 6.3989E-10 |
| 17 | 0 | -6.3985E-05 | 6.2073E-07 | -1.1467E-08 | 4.3291E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.09 | mm | 0.0324 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 16.05 | mm | 0.0642 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 31.28 | mm | 0.125 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
