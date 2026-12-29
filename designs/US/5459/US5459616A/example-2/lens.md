# Zoom lens, 6 elements, 39.33 to 67.55 mm, f/4.66 to 8

- lens: US5459616A/example-2
- source: US5459616A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 67.55
- f_number: 4.66 to 8
- half_field_deg: 28.77 to 17.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system". It has 6
elements and 2 aspheric surfaces. The focal length is 39.33 to 67.55 mm at f/4.66 to 8, with a half
field of 28.77 to 17.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.66 | 28.775 | 13.065 | 10.055353 |
| 2 | 51.54 | 6.1 | 22.74 | 7.359 | 22.938307 |
| 3 | 67.55 | 8 | 17.73 | 3.002 | 39.834195 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.783 | 2.78 | 1.6968 / 56.49 | element 1 |
| 2 | 103.248 | 1.31 | air |  |
| 3 | -22.092 | 1.2 | 1.834 / 37.16 | element 2 |
| 4 | 29.164 | 2.35 | air |  |
| 5 | infinity | 3.48 | 1.51633 / 64.15 | element 3 |
| 6 | -14.976 | 0.15 | air |  |
| 7 | 39.582 | 2.57 | 1.53172 / 48.9 | element 4 |
| 8 | -54.478 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -45.293 | 3.18 | 1.49241 / 57.66 | element 5, asphere |
| 11 | -17.969 | 3.82 | air | asphere |
| 12 | -12.221 | 1.6 | 1.72916 / 54.68 | element 6 |
| 13 | -86.965 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.1944E-06 | 3.7635E-07 | -6.7287E-09 |
| 11 | -0.0105 | -3.3747E-05 | 3.0389E-07 | -7.9252E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.06 | mm | 0.0402 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 51.54 | mm | 0.206 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.94 | mm | 0.0918 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.83 | mm | 0.159 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
