# Zoom lens, 11 elements, 4.8 to 84.06 mm, f/2.88 to 4.6

- lens: US7339748B2/example-3
- source: US7339748B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 84.06
- f_number: 2.88 to 4.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Variable magnification optical
system". It has 11 elements and 3 aspheric surfaces. The focal length is 4.8 to 84.06 mm at f/2.88
to 4.6, with a half field of 35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.88 | 35 | 1 | 25.31 | 4.58 | 7.65 |
| 2 | 20.09 | 4 | not given | 19.85 | 6.63 | 9.71 | 15.04 |
| 3 | 84.06 | 4.6 | not given | 36.05 | 1.02 | 36.86 | 6.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.148 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 29.744 | 4.82 | 1.497 / 81.61 | element 2 |
| 3 | 114.476 | 0.1 | air |  |
| 4 | 47.643 | 3.28 | 1.747989 / 50.8 | element 3 |
| 5 | 237.152 | d5 | air |  |
| 6 | 36.81 | 1.1 | 1.883 / 40.79 | element 4 |
| 7 | 7.432 | 4.82 | air |  |
| 8 | -26.569 | 0.9 | 1.8042 / 46.5 | element 5 |
| 9 | 8.523 | 3.3 | 1.84666 / 23.78 | element 6 |
| 10 | 397.026 | d10 | air |  |
| 11 | infinity | 2.47 | air | stop |
| 12 | 7.998 | 2.52 | 1.542054 / 52.38 | element 7, asphere |
| 13 | 39.343 | 1.43 | air |  |
| 14 | 17.327 | 0.84 | 1.84666 / 23.78 | element 8 |
| 15 | 8.423 | 1.38 | air |  |
| 16 | 15.371 | 2.46 | 1.497 / 81.61 | element 9 |
| 17 | -20.462 | d17 | air |  |
| 18 | 16.997 | 1.93 | 1.53048 / 55.72 | element 10, asphere |
| 19 | 111.561 | 1.2 | 1.62017 / 24.01 | element 11 |
| 20 | 39.993 | d20 | air | asphere |
| 21 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | -1.64641E-04 | -1.25273E-07 | -1.52786E-07 | 6.35841E-09 | -1.13240E-10 |
| 18 | 0 | -2.05221E-04 | -3.78968E-07 | -6.13299E-08 | -1.70589E-09 | 0 |
| 20 | 0 | -1.48476E-04 | 1.05013E-06 | -3.01859E-07 | 1.25913E-08 | -2.82626E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.0192 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 20.09 | mm | 0.0804 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 84.06 | mm | 0.336 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text prints two values A12 for the three aspheric surfaces 12, 18 and 20, without saying which
  has none. Real rays prove that the first belongs to surface 12. The second is given to surface 20,
  where it continues the row of the other terms; on surface 18 the difference would be small on the
  axis.
- The half field at position 1 is the one that the patent names for the invention as a whole, not
  next to the table.
