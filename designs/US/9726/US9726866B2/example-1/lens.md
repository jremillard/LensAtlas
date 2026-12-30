# Zoom lens, 12 elements, 3.78 to 74.43 mm, f/1.85 to 2.88

- lens: US9726866B2/example-1
- source: US9726866B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.78 to 74.43
- f_number: 1.85 to 2.88
- half_field_deg: 36.07 to 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 3.78 to 74.43 mm at
f/1.85 to 2.88, with a half field of 36.07 to 2.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.78 | 1.85 | 36.07 | 0.94 | 29.83 | 7.64 | 4.84 | 7.04 | 1.031078 |
| 2 | 28.09 | 2.68 | 5.6 | 23.29 | 7.48 | 2.85 | 4.12 | 12.55 | 1.077099 |
| 3 | 74.43 | 2.88 | 2.12 | 28.88 | 1.9 | 2.85 | 9.28 | 7.39 | 1.039001 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.363 | 1.55 | 1.85478 / 24.8 | element 1 |
| 2 | 30.86 | 6.28 | 1.59282 / 68.6 | element 2 |
| 3 | -308.803 | 0.2 | air |  |
| 4 | 30.208 | 3.59 | 1.83481 / 42.7 | element 3 |
| 5 | 100.485 | d5 | air |  |
| 6 | 248.972 | 0.8 | 1.91082 / 35.3 | element 4 |
| 7 | 7.731 | 3.28 | air |  |
| 8 | -42.97 | 0.65 | 1.83481 / 42.7 | element 5 |
| 9 | 30.582 | 1.39 | air |  |
| 10 | -21.227 | 0.6 | 1.83481 / 42.7 | element 6 |
| 11 | -394.864 | 0.17 | air |  |
| 12 | 29.903 | 2.14 | 1.95906 / 17.5 | element 7 |
| 13 | -40.022 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.641 | 3.17 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -195.002 | 4.23 | air |  |
| 17 | 33.596 | 0.6 | 2.001 / 29.1 | element 9 |
| 18 | 8.88 | 0.44 | air |  |
| 19 | 12.155 | 2.19 | 1.55332 / 71.7 | element 10, asphere |
| 20 | -164.942 | d20 | air |  |
| 21 | 13.336 | 3.19 | 1.63654 / 55.4 | element 11 |
| 22 | -17.04 | 0.6 | 1.84656 / 23.9 | element 12 |
| 23 | -55.163 | d23 | air |  |
| 24 | infinity | 1.97 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -1.03637 | 5.15644E-05 | 8.02003E-08 |
| 19 | -0.732904 | -2.11685E-05 | 5.90416E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.78 | mm | 0.0151 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 28.09 | mm | 0.112 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 74.43 | mm | 0.298 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 28.2157). The
  patent means something else, or the number was misread.
