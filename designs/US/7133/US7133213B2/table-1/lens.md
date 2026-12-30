# Zoom lens, 16 elements, 18.7 to 67.9 mm, f/3.6 to 4.6

- lens: US7133213B2/table-1
- source: US7133213B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.7 to 67.9
- f_number: 3.6 to 4.6
- half_field_deg: 38.05 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and one
aspheric surface. The focal length is 18.7 to 67.9 mm at f/3.6 to 4.6, with a half field of 38.05 to
11.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.7 | 3.6 | 38.05 | 2.98 | 15.5 | 0.98 | 11.77 | 38.100142 |
| 2 | 35 | 4.2 | 21.7 | 15.56 | 7.83 | 6.94 | 5.82 | 44.051919 |
| 3 | 67.9 | 4.6 | 11.55 | 31.36 | 2.84 | 10.68 | 2.07 | 47.793151 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.208 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 62.167 | 6.8 | 1.64 / 60.1 | element 2 |
| 3 | 7839.7782 | 0.1 | air |  |
| 4 | 42.7904 | 5.3 | 1.713 / 53.9 | element 3 |
| 5 | 95.6571 | d5 | air |  |
| 6 | 110.5079 | 0.08 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 55.0277 | 1.2 | 1.804 / 46.6 | element 5 |
| 8 | 11.3585 | 5.9 | air |  |
| 9 | -23.6967 | 0.9 | 1.804 / 46.6 | element 6 |
| 10 | 45.6574 | 0.3 | air |  |
| 11 | 29.9481 | 4.1 | 1.79504 / 28.5 | element 7 |
| 12 | -22.3485 | 0.8 | air |  |
| 13 | -15.5733 | 0.8 | 1.804 / 46.6 | element 8 |
| 14 | -28.1711 | d14 | air |  |
| 15 | 58.1769 | 0.8 | 1.8044 / 39.6 | element 9 |
| 16 | 15.8142 | 3.2 | 1.49782 / 82.6 | element 10 |
| 17 | -68.9654 | 0.1 | air |  |
| 18 | 21.2876 | 3.1 | 1.48749 / 70.4 | element 11 |
| 19 | -36.772 | d19 | air |  |
| 20 | -344.6416 | 2.2 | 1.84666 / 23.8 | element 12 |
| 21 | -26.9474 | 0.28 | air |  |
| 22 | -21.8702 | 1 | 1.83481 / 42.7 | element 13 |
| 23 | 54.7759 | d23 | air |  |
| 24 | -1292.7371 | 4.8 | 1.49782 / 82.5 | element 14 |
| 25 | -19.1593 | 0.1 | air |  |
| 26 | 54.2606 | 4.7 | 1.49782 / 82.5 | element 15 |
| 27 | -32.1957 | 1.1 | air |  |
| 28 | -21.8468 | 1.1 | 1.80518 / 25.4 | element 16 |
| 29 | -59.8511 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 14.4398 | 2.5511E-05 | -7.9835E-09 | -2.6853E-10 | 2.206E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.7 | mm | 0.0748 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 38.1001). The
  patent means something else, or the number was misread.
