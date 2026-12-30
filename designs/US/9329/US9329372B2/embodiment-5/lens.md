# Zoom lens, 16 elements, 18 to 72 mm, f/4

- lens: US9329372B2/embodiment-5
- source: US9329372B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18 to 72
- f_number: 4
- half_field_deg: 40.82 to 12.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 16 elements and 4 aspheric surfaces. The focal length is 18 to 72 mm at f/4, with
a half field of 40.82 to 12.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 |
|---|---|---|---|---|---|---|
| 1 | 18 | 4 | 40.82 | 38.04 | 2.43 | 40.3 |
| 2 | 36 | 4 | 23.36 | 16.77 | 35.62 | 28.38 |
| 3 | 72 | 4 | 12.19 | 7.02 | 72.78 | 0.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.98756 | 3 | 1.696797 / 55.53 | element 1, asphere |
| 2 | 35.88815 | 28.76364 | air |  |
| 3 | -983.76737 | 2 | 1.51633 / 64.14 | element 2 |
| 4 | 114.44384 | 4.80848 | air |  |
| 5 | -140.00941 | 2 | 1.58913 / 61.14 | element 3 |
| 6 | 68.19706 | 0.05717 | air |  |
| 7 | 61.3597 | 5.4845 | 1.805181 / 25.42 | element 4 |
| 8 | 126.76209 | d8 | air |  |
| 9 | 133.52188 | 9.39853 | 1.496999 / 81.54 | element 5 |
| 10 | -97.417 | 0.17467 | air |  |
| 11 | 74.19099 | 13.22655 | 1.43875 / 94.93 | element 6 |
| 12 | -63.85836 | 2 | 1.85478 / 24.8 | element 7 |
| 13 | -133.80088 | 0.2 | air |  |
| 14 | 218.51676 | 6.75488 | 1.583126 / 59.38 | element 8, asphere |
| 15 | -100.84106 | d15 | air | asphere |
| 16 | -38.76564 | 1 | 1.583126 / 59.38 | element 9, asphere |
| 17 | 64.33231 | 2.5 | air |  |
| 18 | -42.23901 | 1 | 1.882997 / 40.76 | element 10 |
| 19 | 150.0536 | 3.78925 | 1.755199 / 27.51 | element 11 |
| 20 | -36.86642 | d20 | air |  |
| 21 | infinity | 1.97983 | air | stop |
| 22 | 56.18245 | 5.18489 | 1.48749 / 70.23 | element 12 |
| 23 | -23.38333 | 1.2 | 1.548141 / 45.79 | element 13 |
| 24 | -81.00659 | 25.19314 | air |  |
| 25 | 68.40261 | 4.42842 | 1.496999 / 81.54 | element 14 |
| 26 | 108773.0277 | 6.75821 | air |  |
| 27 | 195.13284 | 5.1494 | 1.496999 / 81.54 | element 15 |
| 28 | -31.255 | 2.11614 | air |  |
| 29 | -28.62267 | 1.2 | 1.90366 / 31.32 | element 16 |
| 30 | -65.47272 | 45.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.19748E-06 | -1.01092E-10 | 2.64659E-14 | 2.61525E-17 | -4.38423E-21 |
| 14 | 0 | -2.04406E-06 | 1.89826E-09 | -4.25645E-12 | 3.33347E-15 | -1.72266E-18 |
| 15 | 0 | -1.30309E-06 | 2.29967E-09 | -4.87658E-12 | 4.0705E-15 | -1.88237E-18 |
| 16 | 0 | 4.51838E-06 | 9.87511E-09 | -1.68427E-10 | 1.18905E-12 | -3.25353E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18 | mm | 0.072 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.03 | mm | 0.18 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.03 | mm | 0.18 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.03 | mm | 0.18 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
