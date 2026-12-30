# Zoom lens, 9 elements, 3.1 to 7.99 mm, f/1.35 to 1.9

- lens: US9880375B2/lens-table-4
- source: US9880375B2
- example: Lens table 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.1 to 7.99
- f_number: 1.35 to 1.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 3.1 to 7.99 mm
at f/1.35 to 1.9. The table gives 3 positions.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.1 | 1.35 | not given | 15.39 | 5.47 | 0.86 |
| 2 | 4.98 | 1.6 | not given | 5.34 | 3.27 | 3.21 |
| 3 | 7.99 | 1.9 | not given | 0.5 | 0.5 | 7.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.087 | 0.85 | 1.816 / 46.62 | element 1 |
| 2 | 10.35 | 3.32 | air |  |
| 3 | 61.431 | 0.8 | 1.43875 / 94.95 | element 2 |
| 4 | 7.23 | 4.52 | air |  |
| 5 | -14.545 | 0.8 | 1.43875 / 94.95 | element 3 |
| 6 | 12.935 | 6 | 1.801 / 34.97 | element 4 |
| 7 | 403.897 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 7.343 | 4.5 | 1.497 / 81.55 | element 5, asphere |
| 10 | -13.06 | 0.3 | air | asphere |
| 11 | 161.361 | 0.8 | 1.757 / 47.82 | element 6 |
| 12 | 7.638 | 0.6 | air |  |
| 13 | 9.259 | 3.5 | 1.59522 / 67.74 | element 7 |
| 14 | -10.043 | 0.31 | air |  |
| 15 | -12.877 | 0.8 | 1.6134 / 44.27 | element 8 |
| 16 | 5.281 | 4.5 | 1.59522 / 67.74 | element 9 |
| 17 | -19.943 | d17 | air | asphere |
| 18 | infinity | 2.78 | 1.51633 / 64.14 |  |
| 19 | infinity | 3.4 | air |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.10073E-04 | -2.90664E-07 | -3.26296E-09 | -3.3017E-10 |
| 10 | 0 | 4.9948E-04 | 6.47974E-07 | 1.03739E-08 | 1.02358E-09 |
| 17 | 0 | 4.37463E-05 | 4.57821E-06 | -1.26918E-07 | 2.53399E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.1 | mm | 0.051 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 4.98 | mm | 0.0199 | printed | lens table of Lens table 4 in text.md |
| f_3 | focal length | position 3 | 7.99 | mm | 0.032 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field was added in the second check from the text of the patent.
