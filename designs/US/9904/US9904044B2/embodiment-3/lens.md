# Zoom lens, 14 elements, 18 to 48 mm, f/2.94 to 3.5

- lens: US9904044B2/embodiment-3
- source: US9904044B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18 to 48
- f_number: 2.94 to 3.5
- half_field_deg: 39.43 to 17.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 18 to 48 mm at
f/2.94 to 3.5, with a half field of 39.43 to 17.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d19 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18 | 2.94 | 39.43 | 32.02 | 1.32 | 6.95 | 14.74 | 0.49 | 40.933097 |
| 2 | 36 | 3.21 | 22.35 | 11.11 | 22.23 | 3.59 | 9.74 | 8.85 | 40.922934 |
| 3 | 48 | 3.5 | 17.14 | 3.37 | 29.97 | 2.42 | 4.14 | 15.61 | 40.94204 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.823 | 2.7 | 1.53775 / 74.7 | element 1, asphere |
| 2 | 27.752 | 31.15 | air |  |
| 3 | -150.39 | 1.5 | 1.729157 / 54.68 | element 2 |
| 4 | 57.57 | 0.72 | air |  |
| 5 | 56.104 | 8.21 | 1.658441 / 50.88 | element 3 |
| 6 | -1072.608 | d6 | air |  |
| 7 | 238.625 | 5.88 | 1.620411 / 60.29 | element 4 |
| 8 | -33.607 | 1.35 | 1.761821 / 26.52 | element 5 |
| 9 | -61.887 | 0.2 | air |  |
| 10 | 47.633 | 4.36 | 1.43875 / 94.93 | element 6 |
| 11 | -169.496 | d11 | air |  |
| 12 | infinity | 1.71 | air | stop |
| 13 | -58.082 | 0.8 | 1.696797 / 55.53 | element 7 |
| 14 | 29.77 | 1.79 | 1.95906 / 17.47 | element 8 |
| 15 | 53.667 | 1.95 | air |  |
| 16 | -24.477 | 1.2 | 1.51633 / 64.14 | element 9 |
| 17 | 40.606 | d17 | air |  |
| 18 | 32.752 | 6.62 | 1.496999 / 81.54 | element 10, asphere |
| 19 | -32.73 | d19 | air |  |
| 20 | 76.09 | 0.97 | 1.785896 / 44.2 | element 11 |
| 21 | 38.996 | 9.33 | 1.496999 / 81.54 | element 12 |
| 22 | -36.584 | d22 | air |  |
| 23 | 38.989 | 10.1 | 1.496999 / 81.54 | element 13 |
| 24 | -26.754 | 0.9 | 1.91082 / 35.25 | element 14 |
| 25 | -399.882 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.99107 | 2.16207E-06 | 4.17797E-10 | -8.79919E-13 | 1.00331E-15 | -2.48813E-19 |
| 18 | 0 | -1.25438E-05 | 3.43408E-08 | -5.6488E-10 | 4.07328E-12 | -1.08661E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18 | mm | 0.072 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.95 | mm | 0.164 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.95 | mm | 0.164 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.95 | mm | 0.164 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
