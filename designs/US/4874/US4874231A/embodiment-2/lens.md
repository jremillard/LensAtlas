# Zoom lens, 21 elements, 12.8 to 67.4 mm, f/1.5

- lens: US4874231A/embodiment-2
- source: US4874231A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.8 to 67.4
- f_number: 1.5
- half_field_deg: 33.05 to 6.7
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 21 elements and 1 aspheric
surface. The focal length is 12.8 to 67.4 mm at f/1.5, with a half field of 33.05 to 6.7 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 26. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d13 | d20 | d22 | d25 | d41 |
|---|---|---|---|---|---|---|---|
| 1 | 12.8 | 33.05 | 1.783 | 65.888 | 8.988 | 15.894 | 11.97592 |
| 2 | 40 | not given | 49.089 | 3.547 | 13.522 | 26.394 | 11.97503 |
| 3 | 67.4 | 6.7 | 62.937 | 5.404 | 9.817 | 14.394 | 11.97441 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 339.738 | 3.4 | 1.62287 / 60.14 | element 1 |
| 2 | 108.122 | 20 | air |  |
| 3 | -249.753 | 2.5 | 1.62287 / 60.14 | element 2 |
| 4 | 141.674 | 1 | air |  |
| 5 | 122.834 | 8 | 1.86954 / 23.01 | element 3 |
| 6 | 213.054 | 8.782 | air |  |
| 7 | 318.127 | 3.3 | 1.86954 / 23.01 | element 4 |
| 8 | 101.285 | 23.5 | 1.49926 / 82.52 | element 5 |
| 9 | -151.087 | 0.2 | air |  |
| 10 | 128.047 | 14.5 | 1.62287 / 60.14 | element 6 |
| 11 | -289.393 | 0.2 | air |  |
| 12 | 76.961 | 11 | 1.49926 / 82.52 | element 7 |
| 13 | 249.76 | d13 | air |  |
| 14 | 107.528 | 1.2 | 1.61992 / 54.01 | element 8 |
| 15 | 22.959 | 11.2 | air |  |
| 16 | -115.19 | 1.2 | 1.65426 / 58.5 | element 9 |
| 17 | 49.661 | 1.6 | air |  |
| 18 | 35.54 | 16.7 | 1.6553 / 38.18 | element 10 |
| 19 | -28.116 | 1.2 | 1.77651 / 49.45 | element 11 |
| 20 | 309.744 | d20 | air |  |
| 21 | -43.137 | 1.5 | 1.77651 / 49.45 | element 12 |
| 22 | -107.766 | d22 | air |  |
| 23 | -71.854 | 2 | 1.80086 / 45.37 | element 13 |
| 24 | -320 | 4.5 | 1.81267 / 25.35 | element 14 |
| 25 | -50.789 | d25 | air |  |
| 26 | 58.324 | 8 | 1.55098 / 45.87 | element 15 |
| 27 | -153.033 | 10 | air | asphere |
| 28 | -45.245 | 2 | 1.72342 / 50.19 | element 16 |
| 29 | 146.257 | 11 | air |  |
| 30 | 217.601 | 10.5 | 1.5204 / 60.23 | element 17 |
| 31 | -53.615 | 0.2 | air |  |
| 32 | 232.17 | 7 | 1.52037 / 69.98 | element 18 |
| 33 | -111.303 | 0.2 | air |  |
| 34 | 137.366 | 2.5 | 1.81267 / 25.35 | element 19 |
| 35 | 38.126 | 13.5 | 1.48914 / 70.41 | element 20 |
| 36 | -193.091 | 0.2 | air |  |
| 37 | 42.377 | 8.5 | 1.52037 / 69.98 | element 21 |
| 38 | 99.668 | 5 | air |  |
| 39 | infinity | 18.5 | 1.51872 / 64.1 | filter or cover plate |
| 40 | infinity | 50.5 | 1.69978 / 55.6 | filter or cover plate |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 27 | 0 | 1.6906E-07 | -2.3358E-10 | 1.7495E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.8 | mm | 0.0512 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67.4 | mm | 0.27 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 11.974 | mm | 0.06 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the claims put it between the fourth and the fifth lens unit.
- The patent prints the cone constant k = 1, which is a sphere in its formula.
- The table was read by an AI from the text of the patent and traced before it was taken.
