# Zoom lens, 9 elements, 3.1 to 7.99 mm, f/1.26 to 1.8

- lens: US9880375B2/lens-table-3
- source: US9880375B2
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.1 to 7.99
- f_number: 1.26 to 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 3.1 to 7.99 mm
at f/1.26 to 1.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d6 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.1 | 1.26 | not given | 15.79 | 6.84 | 0.5 |
| 2 | 4.98 | 1.4 | not given | 6.56 | 2.74 | 2.4 |
| 3 | 7.99 | 1.8 | not given | 0.5 | 0.5 | 5.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.23 | 0.85 | 1.816 / 46.62 | element 1 |
| 2 | 7.809 | 5.74 | air |  |
| 3 | -14.763 | 0.8 | 1.43875 / 94.95 | element 2 |
| 4 | 10.048 | 7.5 | 1.72047 / 34.71 | element 3 |
| 5 | 411.189 | d5 | air | asphere |
| 6 | infinity | d6 | air | stop |
| 7 | 11.722 | 3.2 | 1.497 / 81.55 | element 4, asphere |
| 8 | -13.208 | 0.15 | air | asphere |
| 9 | 28.84 | 2.7 | 1.497 / 81.55 | element 5 |
| 10 | -13.831 | 0.8 | 1.757 / 47.82 | element 6 |
| 11 | 12.765 | 0.4 | air |  |
| 12 | 14.395 | 3.5 | 1.59522 / 67.74 | element 7 |
| 13 | -9.848 | 0.15 | air |  |
| 14 | 212.958 | 0.8 | 1.6134 / 44.27 | element 8 |
| 15 | 4.755 | 4.5 | 1.59522 / 67.74 | element 9 |
| 16 | 33.776 | d16 | air | asphere |
| 17 | infinity | 2.78 | 1.51633 / 64.14 |  |
| 18 | infinity | 2.5 | air |  |
| 19 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 3.96735E-05 | -8.3443E-08 | 1.24422E-08 | 0 |
| 7 | 0 | -2.34818E-04 | -1.72668E-07 | 1.76004E-08 | 1.58866E-09 |
| 8 | 0 | 2.14493E-04 | 2.01999E-06 | -3.7424E-08 | 3.32619E-09 |
| 16 | 0 | 2.41012E-04 | 2.48282E-06 | 6.17452E-08 | -6.56441E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.1 | mm | 0.051 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 4.98 | mm | 0.0199 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 7.99 | mm | 0.032 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field was added in the second check from the text of the patent.
