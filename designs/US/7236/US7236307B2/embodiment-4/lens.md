# Zoom lens, 9 elements, 6 to 23.18 mm, f/2.85 to 4.81

- lens: US7236307B2/embodiment-4
- source: US7236307B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 23.18
- f_number: 2.85 to 4.81
- half_field_deg: 36.85 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and imaging apparatus using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6 to 23.18 mm at f/2.85 to
4.81, with a half field of 36.85 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.85 | 36.85 | 1.3 | 13.73 | 1.86 | 3.39 |
| 2 | 11.56 | 3.3 | 21.5 | 9.73 | 4.5 | 5.75 | 4.98 |
| 3 | 23.18 | 4.81 | 11 | 17.04 | 1.5 | 21.84 | 2.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.76 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 29.82 | 4.99 | 1.58313 / 59.38 | element 2 |
| 3 | 372.16 | d3 | air |  |
| 4 | 435.64 | 1.2 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 6.85 | 3.11 | air |  |
| 6 | 98.9 | 1.1 | 1.741 / 52.64 | element 4 |
| 7 | 10.14 | 0.4 | air |  |
| 8 | 9.72 | 2.73 | 1.80518 / 25.42 | element 5 |
| 9 | 165.87 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 7.22 | 3.7 | 1.7725 / 49.6 | element 6 |
| 12 | -23.01 | 0.65 | air |  |
| 13 | -12.89 | 1.02 | 1.84666 / 23.78 | element 7 |
| 14 | 12.44 | 0.59 | air |  |
| 15 | 828.06 | 1.74 | 1.788 / 47.37 | element 8, asphere |
| 16 | -18.69 | d16 | air | asphere |
| 17 | 13.97 | 4.26 | 1.51633 / 64.14 | element 9 |
| 18 | -35.32 | d18 | air |  |
| 19 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.56 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -355.2153 | 1.03E-04 | -4.6263E-07 | 1.1657E-09 |
| 15 | 20900 | -2.0237E-04 | 1.3359E-06 | 1.9654E-06 |
| 16 | 0.5117 | 4.3126E-04 | 2.435E-06 | 3.0521E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 11.56 | mm | 0.0462 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 23.18 | mm | 0.0927 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 150 for d9 at position 3. It is 1.50, as in the other embodiments and as follows
  from the focal length.
