# Zoom lens, 10 elements, 3.1 to 7.99 mm, f/1.4 to 2

- lens: US9880375B2/lens-table-8
- source: US9880375B2
- example: Lens table 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.1 to 7.99
- f_number: 1.4 to 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 3.1 to 7.99 mm
at f/1.4 to 2. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d8 | d19 |
|---|---|---|---|---|---|---|
| 1 | 3.1 | 1.4 | not given | 15.17 | 6.39 | 0.78 |
| 2 | 4.98 | 1.6 | not given | 5.61 | 3.27 | 3.06 |
| 3 | 7.99 | 2 | not given | 0.5 | 0.5 | 6.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.787 | 0.85 | 1.83481 / 42.73 | element 1 |
| 2 | 7.075 | 3.9 | air |  |
| 3 | 101.316 | 0.8 | 1.497 / 81.55 | element 2 |
| 4 | 11.085 | 2.73 | air |  |
| 5 | -16.593 | 0.8 | 1.43875 / 94.95 | element 3 |
| 6 | 11.665 | 5.5 | 1.72047 / 34.71 | element 4 |
| 7 | -84.315 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 19.529 | 3 | 1.497 / 81.55 | element 5, asphere |
| 10 | -19.282 | 0.29 | air |  |
| 11 | 13.67 | 3.5 | 1.497 / 81.55 | element 6 |
| 12 | -15.993 | 0.15 | air |  |
| 13 | -85.322 | 0.8 | 1.757 / 47.82 | element 7 |
| 14 | 8.086 | 0.5 | air |  |
| 15 | 9.26 | 3.5 | 1.59522 / 67.74 | element 8 |
| 16 | -10.361 | 0.15 | air |  |
| 17 | -15.147 | 1 | 1.6134 / 44.27 | element 9 |
| 18 | 4.8141616 | 4.7 | 1.59522 / 67.74 | element 10 |
| 19 | -59.23464 | d19 | air | asphere |
| 20 | infinity | 2 | 1.51633 / 64.14 |  |
| 21 | infinity | 3 | air |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.8096E-04 | -3.6695E-06 | 8.96363E-08 | -2.69984E-09 |
| 19 | 0 | 2.76278E-04 | 2.921E-06 | -1.92687E-07 | 2.24851E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.1 | mm | 0.051 | printed | lens table of Lens table 8 in text.md |
| f_2 | focal length | position 2 | 4.98 | mm | 0.0199 | printed | lens table of Lens table 8 in text.md |
| f_3 | focal length | position 3 | 7.99 | mm | 0.032 | printed | lens table of Lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field was added in the second check from the text of the patent.
