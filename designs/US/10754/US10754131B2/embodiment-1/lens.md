# Zoom lens, 9 elements, 56.8 to 193.99 mm, f/4.6 to 6.49

- lens: US10754131B2/embodiment-1
- source: US10754131B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.8 to 193.99
- f_number: 4.6 to 6.49
- half_field_deg: 13.52 to 4.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
9 elements and 4 aspheric surfaces. The focal length is 56.8 to 193.99 mm at f/4.6 to 6.49, with a
half field of 13.52 to 4.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 56.8 | 4.6 | 13.52 | 4.69 | 43.52 | 12.69 | 49.39 |
| 2 | 120 | 6.49 | 6.49 | 46.53 | 18.26 | 14.08 | 73.26 |
| 3 | 193.99 | 6.49 | 4.03 | 61.19 | 1.12 | 31.22 | 73.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.553 | 2.71 | 1.48749 / 70.2 | element 1 |
| 2 | 1380.13 | 0.15 | air |  |
| 3 | 58.967 | 2.95 | 1.6308 / 23.9 | element 2, asphere |
| 4 | 46.989 | d4 | air | asphere |
| 5 | -53.721 | 0.8 | 1.71999 / 50.2 | element 3 |
| 6 | 28.833 | 2.33 | 2.00069 / 25.5 | element 4 |
| 7 | 60.4 | d7 | air |  |
| 8 | infinity | 2.06 | air |  |
| 9 | 27.645 | 6.31 | 1.497 / 81.6 | element 5 |
| 10 | -48.02 | 1 | 1.92119 / 24 | element 6 |
| 11 | -115.545 | 9.43 | air |  |
| 12 | infinity | 0.57 | air |  |
| 13 | 107.444 | 3.81 | 1.5311 / 55.9 | element 7, asphere |
| 14 | -139.786 | d14 | air | asphere |
| 15 | -99.127 | 1.84 | 2.00069 / 25.5 | element 8 |
| 16 | -34.041 | 2.54 | air |  |
| 17 | -28.639 | 0.7 | 1.8061 / 33.3 | element 9 |
| 18 | 528.798 | 4 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.7083E-06 | 1.43692E-09 | 9.1433E-12 | -5.40331E-14 | 1.16225E-16 |
| 4 | 0 | -3.26177E-06 | 2.14456E-09 | 7.19662E-12 | -6.00382E-14 | 1.56913E-16 |
| 13 | 0 | -1.07966E-05 | 7.74767E-09 | -2.42652E-10 | 3.30575E-12 | -8.72318E-15 |
| 14 | 0 | -1.68989E-07 | 1.44393E-08 | -1.76479E-10 | 3.17738E-12 | -8.64489E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.8 | mm | 0.227 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 53.39 | mm | 0.214 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 77.26 | mm | 0.309 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 193.99 | mm | 0.776 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 77.26 | mm | 0.309 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
