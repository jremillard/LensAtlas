# Zoom lens, 18 elements, 16 to 45 mm, f/2.8

- lens: US9329372B2/embodiment-2
- source: US9329372B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 45
- f_number: 2.8
- half_field_deg: 44.18 to 19.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 3 aspheric surfaces. The focal length is 16 to 45 mm at f/2.8,
with a half field of 44.18 to 19.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d17 | d22 |
|---|---|---|---|---|---|---|
| 1 | 16 | 2.8 | 44.18 | 40.43 | 2.46 | 38.9 |
| 2 | 26.88 | 2.8 | 30.05 | 22.58 | 31.99 | 27.22 |
| 3 | 45 | 2.8 | 19.06 | 13 | 66.12 | 2.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.17014 | 3 | 1.772499 / 49.6 | element 1, asphere |
| 2 | 29.67131 | 20.27934 | air |  |
| 3 | -83.50875 | 2 | 1.696797 / 55.53 | element 2 |
| 4 | 54.23801 | 0.2 | air |  |
| 5 | 51.45567 | 6.07171 | 1.85478 / 24.8 | element 3 |
| 6 | 130.5 | 2.99205 | air |  |
| 7 | 225.36754 | 7.87693 | 1.496999 / 81.54 | element 4 |
| 8 | -69.99417 | 0.15369 | air |  |
| 9 | -267.94137 | 2 | 1.772499 / 49.6 | element 5 |
| 10 | 199.59718 | d10 | air |  |
| 11 | -154856.85999 | 5.13719 | 1.51633 / 64.14 | element 6 |
| 12 | -118.83885 | 0.2 | air |  |
| 13 | 85.50323 | 12.83275 | 1.59522 / 67.74 | element 7 |
| 14 | -55.16316 | 2 | 1.85478 / 24.8 | element 8 |
| 15 | -107.13276 | 0.2 | air |  |
| 16 | 258.24126 | 5.32192 | 1.583126 / 59.38 | element 9, asphere |
| 17 | -176.74761 | d17 | air | asphere |
| 18 | -72.43254 | 1 | 1.651597 / 58.55 | element 10 |
| 19 | 112.26397 | 1.2 | air |  |
| 20 | -148.48145 | 1 | 1.834 / 37.16 | element 11 |
| 21 | 41.15553 | 4.25211 | 1.805181 / 25.42 | element 12 |
| 22 | -207.22494 | d22 | air |  |
| 23 | infinity | 2.29891 | air | stop |
| 24 | 56.83698 | 3.99881 | 1.729157 / 54.68 | element 13 |
| 25 | -91.55085 | 1.2 | 1.720467 / 34.7 | element 14 |
| 26 | 354.0025 | 17.77415 | air |  |
| 27 | 116.29624 | 1.2 | 1.654115 / 39.7 | element 15 |
| 28 | 64.60211 | 3.60724 | 1.496999 / 81.54 | element 16 |
| 29 | -119.30244 | 6.75821 | air |  |
| 30 | 85.22775 | 6.17293 | 1.43875 / 94.93 | element 17 |
| 31 | -24.88647 | 0.38396 | air |  |
| 32 | -24.69675 | 1.2 | 1.720467 / 34.7 | element 18 |
| 33 | -69.60366 | 43.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.50679E-06 | -7.99208E-10 | 4.81444E-13 | -1.74689E-16 | 3.59817E-20 |
| 16 | 0 | -2.17519E-06 | 3.05858E-09 | -2.68615E-12 | 2.33037E-15 | 8.32786E-19 |
| 17 | 0 | -1.97934E-06 | 3.49219E-09 | -3.1613E-12 | 2.73213E-15 | 7.64582E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.27 | mm | 0.173 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 26.88 | mm | 0.108 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.27 | mm | 0.173 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.27 | mm | 0.173 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
