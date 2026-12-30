# Zoom lens, 19 elements, 15 to 45 mm, f/2.41 to 3.5

- lens: US9904044B2/embodiment-8
- source: US9904044B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15 to 45
- f_number: 2.41 to 3.5
- half_field_deg: 44.62 to 18.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 19 elements and 3 aspheric surfaces. The focal length is 15 to 45 mm at
f/2.41 to 3.5, with a half field of 44.62 to 18.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d15 | d17 | d23 | d27 | d30 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15 | 2.41 | 44.62 | 24.52 | 0.5 | 0.4 | 14.65 | 1.59 | 2.36 | 40.987933 |
| 2 | 30 | 2.9 | 26.26 | 8.68 | 3.15 | 13.59 | 8.41 | 6.24 | 3.95 | 40.999286 |
| 3 | 45 | 3.5 | 18.21 | 4.72 | 0.5 | 20.2 | 2.27 | 11.64 | 4.68 | 40.986906 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.472 | 2.8 | 1.651597 / 58.55 | element 1, asphere |
| 2 | 28.188 | 6.2 | air |  |
| 3 | 32.615 | 2 | 1.729157 / 54.68 | element 2 |
| 4 | 21.98 | 13.32 | air |  |
| 5 | -49.732 | 1.8 | 1.496999 / 81.54 | element 3 |
| 6 | 37.332 | 1.31 | air |  |
| 7 | 51.024 | 4.83 | 1.647689 / 33.79 | element 4 |
| 8 | 117.338 | 1.81 | air |  |
| 9 | -272.351 | 3.93 | 1.51633 / 64.14 | element 5 |
| 10 | -43.468 | 2.5 | air |  |
| 11 | -528.451 | 1.68 | 1.92286 / 18.9 | element 6 |
| 12 | 241.848 | d12 | air |  |
| 13 | 45.558 | 1.5 | 2.00069 / 25.46 | element 7 |
| 14 | 33.237 | 5.25 | 1.59522 / 67.74 | element 8 |
| 15 | -106.481 | d15 | air |  |
| 16 | 40.571 | 5.55 | 1.496999 / 81.54 | element 9, asphere |
| 17 | -69.99 | d17 | air | asphere |
| 18 | infinity | 3 | air | stop |
| 19 | -79.784 | 1 | 1.882997 / 40.76 | element 10 |
| 20 | 15.234 | 3.46 | 1.808095 / 22.76 | element 11 |
| 21 | -686.219 | 1.16 | air |  |
| 22 | -35.503 | 1 | 1.816 / 46.62 | element 12 |
| 23 | 60.738 | d23 | air |  |
| 24 | -187.45 | 4 | 1.53775 / 74.7 | element 13 |
| 25 | -30.075 | 0.2 | air |  |
| 26 | 33.121 | 6.32 | 1.43875 / 94.93 | element 14 |
| 27 | -215.883 | d27 | air |  |
| 28 | 66.857 | 3.35 | 1.92286 / 18.9 | element 15 |
| 29 | -2017.462 | 1 | 2.00069 / 25.46 | element 16 |
| 30 | 29.686 | d30 | air |  |
| 31 | 48.297 | 8.5 | 1.729157 / 54.68 | element 17 |
| 32 | -33.333 | 0.8 | 2.00069 / 25.46 | element 18 |
| 33 | -118.506 | 0.2 | air |  |
| 34 | 114.93 | 5.5 | 1.53775 / 74.7 | element 19 |
| 35 | -67.536 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.25376 | 2.38111E-06 | -5.36706E-10 | -1.36021E-12 | 2.70681E-15 | -1.78443E-18 |
| 16 | -0.803251 | -4.09302E-06 | 1.86617E-08 | -5.14357E-10 | 3.51384E-12 | -1.06379E-14 |
| 17 | 0.488557 | -4.09768E-06 | -6.59431E-10 | -2.1967E-10 | 1.82277E-12 | -6.8951E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15 | mm | 0.06 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41 | mm | 0.164 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41 | mm | 0.164 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41 | mm | 0.164 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
