# Zoom lens, 18 elements, 8.3 to 166 mm, f/2.7 to 5.6

- lens: US10197780B2/lens-table-4
- source: US10197780B2
- example: Lens table 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.3 to 166
- f_number: 2.7 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 8.3 to 166 mm
at f/2.7 to 5.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d16 | d22 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.3 | 2.7 | not given | 0.78 | 0.92 | 41.12 | 20.27 | 2.56 | 2.3 | 11.95 |
| 2 | 54.09 | 4.8 | not given | 28.3 | 1.21 | 13.31 | 3.65 | 4.42 | 13.26 | 15.76 |
| 3 | 166 | 5.6 | not given | 40.09 | 1.98 | 0.74 | 0.85 | 0.75 | 14.17 | 21.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.736 | 1.62 | 1.90366 / 31.3 | element 1 |
| 2 | 53.787 | 8.35 | 1.43875 / 94.9 | element 2 |
| 3 | -360.137 | 0.17 | air |  |
| 4 | 57.306 | 2.47 | 1.43875 / 94.9 | element 3 |
| 5 | 133.621 | 0.17 | air |  |
| 6 | 45.781 | 3.44 | 1.497 / 81.5 | element 4 |
| 7 | 239.7 | d7 | air |  |
| 8 | -467.751 | 0.9 | 1.883 / 40.8 | element 5 |
| 9 | 13.276 | 4.2 | air |  |
| 10 | 21820.281 | 1 | 1.58313 / 59.4 | element 6, asphere |
| 11 | 46.904 | 2.98 | air | asphere |
| 12 | -17.276 | 0.6 | 1.43875 / 94.9 | element 7 |
| 13 | 154.536 | d13 | air |  |
| 14 | 112.378 | 2.01 | 1.92286 / 18.9 | element 8 |
| 15 | -68.622 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 16.67 | 5.14 | 1.618 / 63.3 | element 9, asphere |
| 18 | -118.283 | 4.48 | air | asphere |
| 19 | 217.419 | 0.63 | 1.883 / 40.8 | element 10 |
| 20 | 16.052 | 0.74 | air |  |
| 21 | 20.759 | 3.54 | 1.43875 / 94.9 | element 11 |
| 22 | -25.005 | d22 | air |  |
| 23 | 16.59 | 0.6 | 1.95375 / 32.3 | element 12 |
| 24 | 13.189 | 2.35 | 1.48749 / 70.2 | element 13 |
| 25 | 104.354 | d25 | air |  |
| 26 | 711.767 | 1.67 | 1.8081 / 22.8 | element 14 |
| 27 | -26.063 | 0.82 | 1.8044 / 39.6 | element 15 |
| 28 | 17.23 | d28 | air |  |
| 29 | 73.956 | 3.34 | 1.48749 / 70.2 | element 16 |
| 30 | -25.528 | 0.73 | 2.00069 / 25.5 | element 17 |
| 31 | -52.147 | 0.17 | air |  |
| 32 | 32.672 | 4.16 | 1.48749 / 70.2 | element 18 |
| 33 | -39.082 | 4 | air |  |
| 34 | infinity | 1.8 | 1.51633 / 64.1 |  |
| 35 | infinity | 8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 5390280 | -1.82962E-05 | -4.48361E-07 | 2.95368E-09 |
| 11 | 4.32864 | -5.14581E-05 | -4.88755E-07 | 3.10878E-09 |
| 17 | -1.28382 | 2.47991E-05 | 1.6656E-08 | 2.06515E-10 |
| 18 | -168.527 | 1.03078E-05 | 3.1544E-08 | -6.44408E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.3 | mm | 0.051 | printed | lens table of Lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.19 | mm | 0.0528 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 54.09 | mm | 0.216 | printed | lens table of Lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.19 | mm | 0.0528 | printed | lens table of Lens table 4 in text.md |
| f_3 | focal length | position 3 | 166 | mm | 0.664 | printed | lens table of Lens table 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.19 | mm | 0.083 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
