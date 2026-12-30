# Wide-angle lens, 14 elements, 20.43 mm, f/2.84

- lens: US4957355A/embodiment-3
- source: US4957355A
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.43
- f_number: 2.84
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 14 elements
and one aspheric surface. The focal length is 20.43 mm at f/2.84, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d20 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 20.43 | 2.84 | 47 | 3.3105 | 1.5974 | 38.1052 |
| 2 | 183.325 | not given | not given | not given | 1.106 | 1.4814 | 40.4905 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.829 | 5.35 | 1.48749 / 70.24 | element 1 |
| 2 | 134.005 | 0.1 | air |  |
| 3 | 25.199 | 1.5 | 1.79504 / 28.61 | element 2 |
| 4 | 10.862 | 5.35 | air |  |
| 5 | 38.806 | 1.3 | 1.67025 / 57.58 | element 3 |
| 6 | 12.467 | 3.2 | air |  |
| 7 | 262.298 | 2.15 | 1.80458 / 25.49 | element 4 |
| 8 | -100.528 | 0.55 | air |  |
| 9 | -375.086 | 1.4 | 1.7481 / 52.28 | element 5 |
| 10 | 13.868 | 5.35 | 1.6727 / 32.16 | element 6 |
| 11 | -51.061 | 0.1 | air |  |
| 12 | 41.413 | 3.5 | 1.6727 / 32.16 | element 7 |
| 13 | 602.176 | 1.1 | air |  |
| 14 | -27.056 | 3.4 | 1.59507 / 35.51 | element 8 |
| 15 | -15.804 | 2.7 | air |  |
| 16 | -38.208 | 3.75 | 1.78797 / 47.53 | element 9 |
| 17 | -16.474 | 1.2 | 1.7847 / 26.07 | element 10 |
| 18 | 103.533 | 1.05 | air |  |
| 19 | 152.349 | 3.2 | 1.50137 / 56.46 | element 11 |
| 20 | -20.336 | d20 | air |  |
| 21 | -80 | 1.8 | 1.49108 / 57.57 | element 12 |
| 22 | -80.001 | d22 | air | asphere |
| 23 | -83.42 | 6 | 1.6968 / 55.61 | element 13 |
| 24 | -14.454 | 1.6 | 1.71736 / 29.48 | element 14 |
| 25 | -27.124 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 2.149E-05 | -4.244E-09 | 5.386E-10 | -2.685E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.43 | mm | 0.0817 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial image distance from the last surface | position 1 | 38.1052 | mm | 0.152 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 40.4905 | mm | 0.162 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance at position 2: calculated from the printed image distance. The patent prints the
  spaces for a near object, but not its distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.