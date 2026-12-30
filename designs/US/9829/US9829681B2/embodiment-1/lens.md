# Camera lens, 13 elements, 53.73 mm, f/3.5

- lens: US9829681B2/embodiment-1
- source: US9829681B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 53.73
- f_number: 3.5
- half_field_deg: 14.26
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 13 elements and one aspheric surface. The focal length is 53.73 mm at
f/3.5, with a half field of 14.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: see the table.
- Stop: surface 11, not marked in this table. It is the only plane surface in air and is taken as
  the stop, as in embodiments 2 and 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d5 | d10 | d16 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 53.73 | 3.5 | 14.26 | infinity | 0 | 0.93 | 8.52 | 1.53 | 12.97 |
| 2 | not given | not given | not given | 119.4 | -0.5 | 4.19 | 5.25 | 7.18 | 7.32 |
| 3 | not given | not given | not given | 69.98 | -1 | 8.29 | 1.16 | 13.34 | 1.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.481 | 3.23 | 1.6516 / 58.5 | element 1 |
| 2 | -79.222 | 0.15 | air |  |
| 3 | 21.104 | 3.68 | 1.62299 / 58.2 | element 2 |
| 4 | -34.926 | 1.3 | 1.84666 / 23.8 | element 3 |
| 5 | 71.129 | d5 | air |  |
| 6 | 98.063 | 1 | 1.834 / 37.2 | element 4 |
| 7 | 13.481 | 2.53 | air |  |
| 8 | -17.717 | 1.1 | 1.762 / 40.1 | element 5 |
| 9 | 19.466 | 2.94 | 1.84666 / 23.8 | element 6 |
| 10 | -34.587 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | -233.884 | 1.94 | 1.788 / 47.4 | element 7 |
| 13 | -25.391 | 1.09 | air |  |
| 14 | 40.302 | 2.74 | 1.6968 / 55.5 | element 8 |
| 15 | -18.763 | 1.2 | 1.6727 / 32.1 | element 9 |
| 16 | -1222.568 | d16 | air |  |
| 17 | -38.346 | 1.22 | 1.84666 / 23.8 | element 10 |
| 18 | -20.374 | 1 | 1.691 / 54.8 | element 11 |
| 19 | 57.221 | d19 | air | asphere |
| 20 | 34.413 | 5.15 | 1.60311 / 60.6 | element 12 |
| 21 | -25.255 | 2.05 | air |  |
| 22 | -20.82 | 1.24 | 1.84666 / 23.8 | element 13 |
| 23 | 483.717 | 17.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | -7.30784E-06 | 1.17385E-08 | -1.9093E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 53.73 | mm | 0.215 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distances of positions 2 and 3 are calculated so that the image stays in its plane. The
  printed magnifications follow from them, which confirms the spaces.
