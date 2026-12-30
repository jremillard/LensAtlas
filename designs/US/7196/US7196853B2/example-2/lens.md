# Zoom lens, 18 elements, 17.5 to 82.48 mm, f/3.61 to 4.48

- lens: US7196853B2/example-2
- source: US7196853B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 82.48
- f_number: 3.61 to 4.48
- half_field_deg: 37.95 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 18 elements and 2 aspheric surfaces. The focal length is 17.5 to 82.48 mm
at f/3.61 to 4.48, with a half field of 37.95 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 3.61 | 37.95 | 2.3 | 18.47 | 1.08 | 9.41 | 36.91636 |
| 2 | 37.99 | not given | not given | 17.58 | 8.11 | 5.97 | 4.52 | 44.656617 |
| 3 | 82.48 | 4.48 | 9.4 | 32.49 | 1.56 | 9.29 | 1.2 | 49.637481 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.366 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 51.329 | 7.9 | 1.772499 / 49.6 | element 2 |
| 3 | 1842.315 | 0.12 | air |  |
| 4 | 43.285 | 4.3 | 1.733997 / 51.5 | element 3 |
| 5 | 94.213 | d5 | air |  |
| 6 | 96.073 | 0.05 | 1.52421 / 51.4 | element 4, asphere |
| 7 | 79.853 | 1.2 | 1.772499 / 49.6 | element 5 |
| 8 | 12.044 | 6.04 | air |  |
| 9 | -45.6 | 1 | 1.772499 / 49.6 | element 6 |
| 10 | 24.054 | 0.15 | air |  |
| 11 | 19.529 | 4.9 | 1.740769 / 27.8 | element 7 |
| 12 | -29.817 | 0.4 | air |  |
| 13 | -22.975 | 1 | 1.696797 / 55.5 | element 8 |
| 14 | -489.926 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 32.59 | 0.9 | 1.834807 / 42.7 | element 9 |
| 17 | 16.456 | 2.9 | 1.48749 / 70.2 | element 10 |
| 18 | -67.158 | 0.15 | air |  |
| 19 | 26.607 | 3.1 | 1.48749 / 70.2 | element 11 |
| 20 | -18.935 | 1 | 1.84666 / 23.9 | element 12 |
| 21 | -26.83 | d21 | air |  |
| 22 | -49.626 | 2 | 1.84666 / 23.9 | element 13 |
| 23 | -17.431 | 0.8 | 1.72342 / 38 | element 14 |
| 24 | 93.982 | 4.5 | air |  |
| 25 | -18.206 | 1.2 | 1.51633 / 64.1 | element 15 |
| 26 | -29.578 | d26 | air |  |
| 27 | -5922.176 | 4.3 | 1.583126 / 59.4 | element 16 |
| 28 | -27.532 | 0.15 | air | asphere |
| 29 | 101.045 | 5.3 | 1.496999 / 81.5 | element 17 |
| 30 | -23.723 | 1.72 | air |  |
| 31 | -19.779 | 1.5 | 1.84666 / 23.9 | element 18 |
| 32 | -35.86 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -18.5891 | 1.33203E-05 | -4.15302E-08 | 9.68962E-11 | -8.34696E-14 |
| 28 | 0.104449 | 3.09979E-06 | -2.93942E-09 | -7.21339E-12 | -2.07062E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 37.99 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 82.48 | mm | 0.33 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
