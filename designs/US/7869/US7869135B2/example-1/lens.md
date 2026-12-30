# Zoom lens, 7 elements, 18.72 to 53.14 mm, f/3.47 to 5.88

- lens: US7869135B2/example-1
- source: US7869135B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.72 to 53.14
- f_number: 3.47 to 5.88
- half_field_deg: 36.1 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and one aspheric surface. The focal length is 18.72 to 53.14 mm at
f/3.47 to 5.88, with a half field of 36.1 to 14.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d16 |
|---|---|---|---|---|---|---|
| 1 | 18.72 | 3.47 | 36.1 | 35.51 | 0 | 35.513206 |
| 2 | 32.67 | 4.44 | 22.7 | 13.16 | 5.35 | 43.87498 |
| 3 | 53.14 | 5.88 | 14.4 | 1.6 | 13.2 | 56.15333 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.339 | 1.5 | 1.622992 / 58.2 | element 1 |
| 2 | 16.771 | 6.42 | air |  |
| 3 | 114.339 | 2.1 | 1.62 / 48 | element 2 |
| 4 | 15.296 | 5.49 | air | asphere |
| 5 | 23.448 | 3.2 | 1.72825 / 28.5 | element 3 |
| 6 | 55.585 | d6 | air |  |
| 7 | 27.384 | 2.3 | 1.570989 / 50.8 | element 4 |
| 8 | -550.424 | 1.09 | air |  |
| 9 | infinity | 2.5 | air | stop |
| 10 | 21.586 | 3.6 | 1.570989 / 50.8 | element 5 |
| 11 | -48.319 | 0.27 | air |  |
| 12 | -32.365 | 8.46 | 1.740769 / 27.8 | element 6 |
| 13 | 18.054 | 0.74 | air |  |
| 14 | 58.094 | 2.7 | 1.581439 / 40.8 | element 7 |
| 15 | -23.519 | d15 | air |  |
| 16 | infinity | d16 | air | flare stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.30054E-05 | -1.07741E-07 | 1.85961E-10 | -2.83514E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.72 | mm | 0.0749 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 32.67 | mm | 0.131 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 53.14 | mm | 0.213 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
