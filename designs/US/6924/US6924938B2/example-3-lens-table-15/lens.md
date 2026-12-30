# Zoom lens, 12 elements, 7.4 to 71.78 mm, f/3.1 to 4.3

- lens: US6924938B2/example-3-lens-table-15
- source: US6924938B2
- example: Example 3 lens table 15, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.4 to 71.78
- f_number: 3.1 to 4.3
- half_field_deg: 33.511 to 3.707
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 5 aspheric surfaces. The focal length is 7.4 to 71.78 mm at f/3.1
to 4.3, with a half field of 33.511 to 3.707 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.4 | 3.1 | 33.511 | 0.531 | 21.53 | 12.868 | 1.705 | 2.407 | 5.789044 |
| 2 | 23.9 | not given | not given | 13.684 | 8.357 | 7.309 | 4.922 | 2.998 | 7.549169 |
| 3 | 71.78 | 4.3 | 3.707 | 20.916 | 1.166 | 1 | 18.194 | 1.7 | 1.945699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.665 | 1.2 | 1.784 / 29.5 | element 1 |
| 2 | 29.362 | 4.45 | 1.62 / 60.3 | element 2 |
| 3 | 360.264 | 0.1 | air |  |
| 4 | 25.711 | 4.956 | 1.62 / 60.2 | element 3, asphere |
| 5 | 6466.354 | d5 | air |  |
| 6 | -319.91 | 1 | 1.777 / 49 | element 4, asphere |
| 7 | 10.529 | 3.482 | air |  |
| 8 | -44.997 | 0.8 | 1.583 / 62.4 | element 5 |
| 9 | 10.693 | 3.955 | 1.75 / 35 | element 6 |
| 10 | -13.121 | 0.8 | 1.773 / 49.6 | element 7 |
| 11 | 44.864 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 11.641 | 1.3 | 1.487 / 70.4 | element 8, asphere |
| 14 | 19.475 | d14 | air |  |
| 15 | 13.988 | 2.548 | 1.502 / 68.8 | element 9, asphere |
| 16 | -24.25 | 0.1 | air |  |
| 17 | 13.903 | 3.198 | 1.693 / 54.1 | element 10 |
| 18 | -18.843 | 3.5 | 1.788 / 33.8 | element 11 |
| 19 | 7.494 | d19 | air |  |
| 20 | 14.815 | 1.587 | 1.487 / 70.4 | element 12, asphere |
| 21 | 967.954 | d21 | air |  |
| 22 | infinity | 0.927 | 1.549 / 69.3 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.5 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.156 | -1.26E-06 | -2.07E-09 | -1.69E-12 | -5.84E-15 |
| 6 | 419.293 | 2.65E-05 | -2.17E-07 | 2.09E-09 | -8.52E-12 |
| 13 | -2.278 | 1.05E-04 | -4.57E-07 | -2.49E-09 | 6.78E-11 |
| 15 | -0.898 | -4.22E-05 | 7.83E-08 | 2.03E-09 | -3.48E-11 |
| 20 | -0.281 | -2.95E-06 | 3.03E-08 | 5.63E-08 | -1.31E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.4 | mm | 0.051 | printed | lens table of Example 3 lens table 15 in text.md |
| f_2 | focal length | position 2 | 23.9 | mm | 0.0956 | printed | lens table of Example 3 lens table 15 in text.md |
| f_3 | focal length | position 3 | 71.78 | mm | 0.287 | printed | lens table of Example 3 lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The last air space d21 cannot be right as printed: with it the image moves by some millimetres
  against the filter while zooming. The sum of d14 or d13, d19, d21 and the distance to the image is
  the same at all positions, so only the split between d21 and the last distance is wrong. The focal
  lengths do not depend on it.
