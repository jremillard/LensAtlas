# Zoom lens, 10 elements, 2.85 to 9.81 mm, f/1.26 to 2.44

- lens: US9880375B2/table-1
- source: US9880375B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.85 to 9.81
- f_number: 1.26 to 2.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 2.85 to 9.81 mm
at f/1.26 to 2.44. The table gives 3 positions.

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
| 1 | 2.85 | 1.26 | not given | 19.32 | 9.2 | 0.5 |
| 2 | 5.29 | 1.59 | not given | 7.34 | 3.27 | 3.49 |
| 3 | 9.81 | 2.44 | not given | 0.5 | 0.5 | 9.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.637 | 0.85 | 1.83481 / 42.73 | element 1 |
| 2 | 7.455 | 5.11 | air |  |
| 3 | -69.055 | 0.8 | 1.43875 / 94.95 | element 2 |
| 4 | 11.891 | 3.09 | air |  |
| 5 | -15.802 | 0.8 | 1.43875 / 94.95 | element 3 |
| 6 | 11.37 | 3.5 | 1.6134 / 44.27 | element 4 |
| 7 | -29.824 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 9.334 | 3.5 | 1.59522 / 67.74 | element 5, asphere |
| 10 | -25.868 | 0.4 | air | asphere |
| 11 | -39.659 | 0.5 | 1.48749 / 70.24 | element 6 |
| 12 | 9.06 | 3.5 | 1.59522 / 67.74 | element 7 |
| 13 | -20.728 | 0.15 | air |  |
| 14 | 46.948 | 0.8 | 1.834 / 37.16 | element 8 |
| 15 | 4.781 | 5.5 | 1.59522 / 67.74 | element 9 |
| 16 | -5.898 | 0.8 | 1.6134 / 44.27 | element 10 |
| 17 | -58.843 | d17 | air | asphere |
| 18 | infinity | 2.78 | 1.51633 / 64.14 |  |
| 19 | infinity | 3.4 | air |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.04562E-04 | -1.53475E-06 | 1.43442E-08 |
| 10 | 0 | 2.02866E-04 | -1.4773E-06 | 3.16029E-08 |
| 17 | 0 | 8.47403E-06 | 8.14422E-06 | -4.39089E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.85 | mm | 0.0114 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 5.29 | mm | 0.0212 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 9.81 | mm | 0.0392 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field was added in the second check from the text of the patent.
