# Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.56 to 5.97

- lens: US7738183B2/example-7
- source: US7738183B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 21.6
- f_number: 2.56 to 5.97
- half_field_deg: 32.76 to 7.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 4.69 to 21.6 mm at f/2.56
to 5.97, with a half field of 32.76 to 7.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.56 | 32.76 | 20.65 | 3.81 | 4.9 | 0.497618 |
| 2 | 12.67 | 4.13 | 13.39 | 5.29 | 14.56 | 4.43 | 0.490899 |
| 3 | 21.6 | 5.97 | 7.95 | 1.81 | 26.19 | 3.09 | 0.451511 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.325 | 1.8 | 1.883 / 40.8 | element 1 |
| 2 | 5.24 | 2.6 | air | asphere |
| 3 | 9.32 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 16.04 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 9.892 | 1.5 | 1.48749 / 70.2 | element 3 |
| 7 | 30.127 | 0.1 | air |  |
| 8 | 6.486 | 2.5 | 1.84273 / 53.9 | element 4, asphere |
| 9 | -8.503 | 0.85 | 1.801 / 35 | element 5 |
| 10 | 4.718 | 0.7 | air |  |
| 11 | 19.605 | 1.3 | 1.53172 / 48.8 | element 6 |
| 12 | -18.975 | d12 | air |  |
| 13 | 21.552 | 1.2 | 1.84273 / 53.9 | element 7 |
| 14 | -511.823 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.64653 | 9.25086E-04 | -1.97992E-07 | -1.23821E-09 | 4.305E-10 |
| 8 | -0.350878 | -5.1283E-05 | 6.45404E-07 | -1.90144E-07 | 5.65296E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 12.67 | mm | 0.0507 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the half field at position 2 is 13.39 degrees, the patent text has 3.39. The
  printed image height (3.02) and focal length (12.67) give 13.4 degrees, as in the other examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
