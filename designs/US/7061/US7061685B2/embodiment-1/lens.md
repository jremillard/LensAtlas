# Zoom lens, 5 elements, 5.53 to 10.54 mm, f/2.88 to 3.95

- lens: US7061685B2/embodiment-1
- source: US7061685B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.53 to 10.54
- f_number: 2.88 to 3.95
- half_field_deg: 31.2 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 5.53 to 10.54 mm at f/2.88 to 3.95, with a half field of 31.2
to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.53 | 2.88 | 31.2 | 9.83 | 1.82 | 4.84 | 1.185261 |
| 2 | 7.87 | not given | not given | 4.97 | 2.55 | 6.36 | 1.186539 |
| 3 | 10.54 | 3.95 | 17.65 | 1.84 | 2.78 | 8.38 | 1.186017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.547 | 1.2 | 1.85 / 40.1 | element 1 |
| 2 | 4.069 | 1.4 | air | asphere |
| 3 | 7.188 | 1.7 | 1.805181 / 25.4 | element 2 |
| 4 | 28.487 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.042 | 2 | 1.7433 / 49.3 | element 3, asphere |
| 7 | -23.428 | 0.2 | air |  |
| 8 | 503.631 | 0.9 | 1.8331 / 23.9 | element 4 |
| 9 | 4.511 | d9 | air | asphere |
| 10 | 24.555 | 1.3 | 1.51633 / 64.1 | element 5 |
| 11 | -11.385 | d11 | air |  |
| 12 | infinity | 2.1 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.76287 | 3.89876E-03 | -1.44321E-04 | 6.17083E-06 | -1.36024E-07 |
| 6 | -0.0831903 | -2.55814E-04 | -4.61725E-06 | -4.27826E-06 | -9.91627E-09 |
| 9 | 0 | 3.76126E-03 | 4.63225E-04 | -1.60906E-05 | 4.86771E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.53 | mm | 0.0221 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 7.87 | mm | 0.0315 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 10.54 | mm | 0.0422 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
