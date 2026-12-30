# Zoom lens, 11 elements, 4.8 to 18.72 mm, f/1.86 to 4.63

- lens: US10197778B2/lens-table-4
- source: US10197778B2
- example: Lens table 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 18.72
- f_number: 1.86 to 4.63
- half_field_deg: 48.89 to 16.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.8 to 18.72 mm
at f/1.86 to 4.63, with a half field of 48.89 to 16.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 1.86 | 48.89 | 9.97 | 11.27 | 2.41 |
| 2 | 9.35 | 2.95 | 30.47 | 11.29 | 2.56 | 9.8 |
| 3 | 18.72 | 4.63 | 16.37 | 2.13 | 0.62 | 20.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.472 | 1.7 | 1.6968 / 55.5 | element 1 |
| 2 | 18.387 | 6.93 | air |  |
| 3 | 45.363 | 1.3 | 1.6968 / 55.5 | element 2 |
| 4 | 17.536 | 5.48 | air |  |
| 5 | 165.663 | 0.9 | 1.59522 / 67.7 | element 3 |
| 6 | 20.071 | 4.9 | air |  |
| 7 | 21.605 | 1.24 | 1.95906 / 17.5 | element 4 |
| 8 | 31.757 | d8 | air |  |
| 9 | -12.502 | 1 | 1.89286 / 20.4 | element 5 |
| 10 | -10.739 | 0.45 | 1.6968 / 55.5 | element 6 |
| 11 | -41.108 | d11 | air |  |
| 12 | infinity | 0.4 | air | stop |
| 13 | 9.378 | 3.51 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -53.7 | 0.71 | air | asphere |
| 15 | 9.486 | 3.75 | 1.497 / 81.5 | element 8 |
| 16 | -12.581 | 0.45 | 1.90366 / 31.3 | element 9 |
| 17 | 14.105 | 1.35 | air |  |
| 18 | 12.741 | 3.62 | 1.4971 / 81.6 | element 10, asphere |
| 19 | 64.411 | 4.69 | air | asphere |
| 20 | 12.093 | 3.26 | 1.85478 / 24.8 | element 11 |
| 21 | 11.946 | d21 | air |  |
| 22 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 1.28333E-05 | 3.96145E-07 | -8.52497E-09 | -4.1664E-11 |
| 14 | 0 | 9.89357E-05 | -5.06533E-08 | -2.57349E-08 | 1.87913E-10 |
| 18 | 0 | -1.95853E-04 | -6.38323E-06 | -3.89524E-07 | -7.96355E-09 |
| 19 | 0 | 4.11532E-04 | 5.70748E-06 | -7.64341E-07 | 7.54527E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 4.41 | mm | 0.0176 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 9.35 | mm | 0.0374 | printed | lens table of Lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 11.81 | mm | 0.0472 | printed | lens table of Lens table 4 in text.md |
| f_3 | focal length | position 3 | 18.72 | mm | 0.0749 | printed | lens table of Lens table 4 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 22.9 | mm | 0.0916 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
