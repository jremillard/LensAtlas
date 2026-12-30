# Zoom lens, 12 elements, 5.57 to 52.5 mm, f/2.7 to 6

- lens: US7251081B2/example-4
- source: US7251081B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.57 to 52.5
- f_number: 2.7 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 5.57 to 52.5 mm at f/2.7 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: image heights up to 3.52.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.57 | 2.7 | not given | 1.2274 | 19.85241 | 7.98445 | 2.2065 | 0.531207 |
| 2 | not given | not given | not given | 14.89085 | 5.59456 | 3.21186 | 19.91373 | 0.531471 |
| 3 | 52.5 | 6 | not given | 19.39413 | 2.60096 | 2.30792 | 29.81295 | 0.531666 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.9297 | 1 | 1.80384 / 33.89 | element 1 |
| 2 | 21.7394 | 3.5 | 1.696797 / 55.53 | element 2 |
| 3 | 159.728 | 0.1 | air |  |
| 4 | 28.2085 | 2 | 1.49782 / 82.56 | element 3 |
| 5 | 515.6394 | d5 | air |  |
| 6 | 43.8393 | 1.1 | 1.882997 / 40.76 | element 4 |
| 7 | 7.2537 | 2.9 | air |  |
| 8 | -11.6415 | 1 | 1.5168 / 64.1 | element 5, asphere |
| 9 | 9.261 | 2.1 | 1.808095 / 22.76 | element 6 |
| 10 | 85.9378 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 12.3859 | 2 | 1.49782 / 82.52 | element 7 |
| 13 | -16.937 | 2.3 | air |  |
| 14 | -9.2792 | 1 | 1.84666 / 23.78 | element 8 |
| 15 | -16.622 | d15 | air |  |
| 16 | 64.7278 | 1.9 | 1.80432 / 40.87 | element 9 |
| 17 | -15.9612 | 0.1 | air | asphere |
| 18 | 8.1828 | 3.2 | 1.49782 / 82.56 | element 10 |
| 19 | -17.6201 | 1 | 1.882997 / 40.76 | element 11 |
| 20 | 8.7793 | d20 | air |  |
| 21 | 11.1172 | 1.7 | 1.531717 / 48.84 | element 12 |
| 22 | 42.3486 | 4.55 | air |  |
| 23 | infinity | 1.5 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 8 | 0.2175 | -2.766E-06 | -2.9352E-09 |
| 17 | -1.3265 | -1.3349E-07 | -3.0406E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.57 | mm | 0.0223 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 52.5 | mm | 0.21 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The focal lengths printed above the spaces belong to another example, so the middle one is not
  known. The spaces give 28.0.
- The patent prints no focal length for position 2.
