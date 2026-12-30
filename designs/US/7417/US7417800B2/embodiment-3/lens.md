# Zoom lens, 9 elements, 6.28 to 16.6 mm, f/2.9 to 5.6

- lens: US7417800B2/embodiment-3
- source: US7417800B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 16.6
- f_number: 2.9 to 5.6
- half_field_deg: 31 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 5 aspheric
surfaces. The focal length is 6.28 to 16.6 mm at f/2.9 to 5.6, with a half field of 31 to 12.1
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.9 | 31 | 13.16 | 3.5 | 1.62 | 3.28 | 0.590281 |
| 2 | 10.2 | 4.2 | 19.8 | 8.08 | 8.27 | 4.41 | 0.8 | 0.589157 |
| 3 | 16.6 | 5.6 | 12.1 | 1 | 6.87 | 11.45 | 2.24 | 0.586159 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80442 / 41.3 | element 1 |
| 2 | 7.578 | 2.02 | air | asphere |
| 3 | infinity | 6.8 | 1.834 / 45.2 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 19.353 | 0.7 | 1.6 / 62.4 | element 2 |
| 6 | 10.896 | 1.36 | 1.85 / 23.6 | element 3 |
| 7 | 23.482 | d7 | air |  |
| 8 | 8.009 | 2 | 1.60093 / 62.9 | element 4, asphere |
| 9 | -29.525 | 1.18 | air | asphere |
| 10 | 5.749 | 1.58 | 1.48755 / 70.3 | element 5 |
| 11 | 14.647 | 0.6 | 1.80599 / 30 | element 6 |
| 12 | 3.318 | 1.2 | 1.53964 / 49.1 | element 7 |
| 13 | 4.985 | d13 | air |  |
| 14 | 11.279 | 1.3 | 1.61999 / 56.6 | element 8 |
| 15 | 24.161 | d15 | air |  |
| 16 | -10.317 | 1.8 | 1.63515 / 46 | element 9, asphere |
| 17 | -6.726 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.51 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.6899E-04 | -4.1581E-06 | 5.5935E-09 |
| 8 | 0 | -1.5155E-04 | -1.2743E-06 | 0 |
| 9 | 0 | 1.4142E-04 | 0 | 0 |
| 16 | 0 | -8.957E-04 | 0 | 0 |
| 17 | 0 | 1.6883E-05 | 4.6079E-06 | -4.242E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 10.2 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 16.6 | mm | 0.0664 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0083 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
