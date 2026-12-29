# Zoom lens, 12 elements, 11.25 to 21.59 mm, f/2.85 to 3.51

- lens: US6943958B2/example-3
- source: US6943958B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.25 to 21.59
- f_number: 2.85 to 3.51
- half_field_deg: 46.7 to 28.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and camera using the same". It
has 12 elements and 3 aspheric surfaces. The focal length is 11.25 to 21.59 mm at f/2.85 to 3.51,
with a half field of 46.7 to 28.45 degrees. The table gives 3 positions.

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
| 1 | 11.25 | 2.85 | 46.7 | 30.02014 | 30.83039 | 0.000089 |
| 2 | 16.09 | 3.1512 | 36.2 | 12.13323 | 39.33862 | 0.000209 |
| 3 | 21.59 | 3.5064 | 28.45 | 1.5434 | 49.00113 | 0.000409 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.4656 | 2.7 | 1.7725 / 49.6 | element 1 |
| 2 | 19.1575 | 3.8376 | air |  |
| 3 | 23.4988 | 2.9 | 1.8061 / 40.92 | element 2 |
| 4 | 12.3518 | 8.7545 | air | asphere |
| 5 | -321.5338 | 1.75 | 1.8044 / 39.59 | element 3 |
| 6 | 38.1909 | 5.6587 | air |  |
| 7 | 51.8517 | 4.25 | 1.74077 / 27.79 | element 4 |
| 8 | -62.4189 | 3.67042 | air |  |
| 9 | -49.81 | 1.7 | 1.883 / 40.76 | element 5 |
| 10 | -634.3371 | 0.1 | air |  |
| 11 | 76.0148 | 2.8 | 1.78472 / 25.68 | element 6 |
| 12 | 279.3232 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 26.6837 | 3.5381 | 1.53172 / 48.84 | element 7 |
| 15 | -58.7525 | 6.6753 | air |  |
| 16 | -105.7861 | 3.2705 | 1.48749 / 70.23 | element 8 |
| 17 | -16.5092 | 1.66 | 1.83481 / 42.72 | element 9 |
| 18 | 483.0727 | 0.5116 | air |  |
| 19 | 31.5949 | 9.634 | 1.58913 / 61.14 | element 10, asphere |
| 20 | -24.9249 | 0.3176 | air | asphere |
| 21 | -43.5703 | 1.37 | 1.8044 / 39.59 | element 11 |
| 22 | 23.2096 | 7.6628 | 1.48749 / 70.23 | element 12 |
| 23 | -18.817 | d23 | air |  |
| 24 | infinity | 4.65 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.2568 | 4.0845E-05 | 7.9534E-09 | 1.4928E-10 | -6.6801E-13 |
| 19 | -2.9863 | 6.2363E-09 | 3.8233E-08 | 2.5629E-10 | -3.2996E-12 |
| 20 | -1.2082 | 2.6128E-05 | 2.9162E-08 | -2.771E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.25 | mm | 0.045 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.09 | mm | 0.0644 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 21.59 | mm | 0.0864 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
