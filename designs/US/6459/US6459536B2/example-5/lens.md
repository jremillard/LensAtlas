# Zoom lens, 7 elements, 36.16 to 107.97 mm, f/3.8 to 11.35

- lens: US6459536B2/example-5
- source: US6459536B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.16 to 107.97
- f_number: 3.8 to 11.35
- half_field_deg: 30.025 to 11.26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 7 elements and 2 aspheric surfaces. The focal length is 36.16 to 107.97 mm
at f/3.8 to 11.35, with a half field of 30.025 to 11.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 36.16 | 3.8 | 30.025 | 17 | 3.920432 |
| 2 | 67.41 | 7.09 | 17.505 | 8.31 | 29.596183 |
| 3 | 107.97 | 11.35 | 11.26 | 4.53 | 63.030168 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.77 | 1.1 | 1.7408 / 27.79 | element 1 |
| 2 | -37.64 | 1.1 | air |  |
| 3 | 110.92 | 2.05 | 1.5254 / 55.81 | element 2, asphere |
| 4 | 229.11 | 4 | air |  |
| 5 | 62.19 | 0.79 | 1.834 / 37.16 | element 3 |
| 6 | 27.86 | 3.45 | 1.5182 / 58.9 | element 4 |
| 7 | -13.43 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -32.02 | 2.35 | 1.5254 / 55.81 | element 5, asphere |
| 10 | -28.02 | 4.28 | air |  |
| 11 | -26.05 | 1.31 | 1.5163 / 64.14 | element 6 |
| 12 | -37.64 | 3.75 | air |  |
| 13 | -14.5 | 1.62 | 1.7292 / 54.68 | element 7 |
| 14 | -61.14 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 7.5594 | -1.0371E-04 | -7.877E-07 | 1.1867E-08 | -2.4625E-10 | 0 |
| 9 | 8.3393 | 6.1247E-05 | 4.2495E-08 | -2.4386E-10 | 1.1753E-10 | -7.7475E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.16 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 67.41 | mm | 0.27 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 107.97 | mm | 0.432 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.89 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.5 | mm | 0.118 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.74 | mm | 0.251 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Example 9 of the patent is the same lens with a longer long end.
- **Doubtful value** `bf_3` (calculated 63.0302): the image distance at the long end hangs on
  indices with four decimals and radii with two. Their rounding explains the difference of 0.3 mm;
  the focal lengths agree.
