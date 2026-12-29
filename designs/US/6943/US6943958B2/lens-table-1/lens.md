# Zoom lens, 12 elements, 11.21 to 21.57 mm, f/2.85 to 3.53

- lens: US6943958B2/lens-table-1
- source: US6943958B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.21 to 21.57
- f_number: 2.85 to 3.53
- half_field_deg: 46.9 to 28.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and camera using the same". It
has 12 elements and 3 aspheric surfaces. The focal length is 11.21 to 21.57 mm at f/2.85 to 3.53,
with a half field of 46.9 to 28.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d23 | d26 |
|---|---|---|---|---|---|---|
| 1 | 11.21 | 2.85 | 46.9 | 29.52601 | 30.74933 | 0.00027 |
| 2 | 16.1 | 3.16 | 36.1 | 11.92308 | 39.35719 | 0.000413 |
| 3 | 21.57 | 3.53 | 28.45 | 1.70262 | 48.97985 | 0.00063 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.5894 | 2.75 | 1.7725 / 49.6 | element 1 |
| 2 | 19.2336 | 4.1319 | air |  |
| 3 | 23.4925 | 2.9 | 1.8061 / 40.92 | element 2 |
| 4 | 12.5636 | 9.3097 | air | asphere |
| 5 | -298.3827 | 1.8 | 1.8044 / 39.59 | element 3 |
| 6 | 43.4758 | 5.3592 | air |  |
| 7 | 57.7472 | 4.32 | 1.7552 / 27.51 | element 4 |
| 8 | -57.7472 | 4.8012 | air |  |
| 9 | -43.5463 | 1.7 | 1.883 / 40.76 | element 5 |
| 10 | -625.1817 | 0.1 | air |  |
| 11 | 70.6025 | 2.8 | 1.78472 / 25.68 | element 6 |
| 12 | 250.1754 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 28.5691 | 3.4441 | 1.57099 / 50.8 | element 7 |
| 15 | -62.3093 | 6.7403 | air |  |
| 16 | -108.7751 | 3.1918 | 1.48749 / 70.23 | element 8 |
| 17 | -16.8629 | 1.66 | 1.83481 / 42.72 | element 9 |
| 18 | 419.5895 | 0.4519 | air |  |
| 19 | 31.3057 | 9.29 | 1.58313 / 59.38 | element 10, asphere |
| 20 | -25.4261 | 0.2606 | air | asphere |
| 21 | -43.7765 | 1.37 | 1.8044 / 39.59 | element 11 |
| 22 | 24.0803 | 7.243 | 1.48749 / 70.23 | element 12 |
| 23 | -18.7623 | d23 | air |  |
| 24 | infinity | 4.65 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.1929 | 3.5604E-05 | -8.7009E-10 | 2.2597E-10 | -8.9735E-13 |
| 19 | -2.5703 | -1.6964E-07 | 2.9944E-08 | 3.6253E-10 | -3.2098E-12 |
| 20 | -1.1772 | 2.7778E-05 | 1.653E-08 | -1.3383E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.21 | mm | 0.0448 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 16.1 | mm | 0.0644 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 21.57 | mm | 0.0863 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
