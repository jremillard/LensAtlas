# Zoom lens, 7 elements, 6.6 to 31 mm, f/3.3 to 5.98

- lens: US7576927B2/example-2
- source: US7576927B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 31
- f_number: 3.3 to 5.98
- half_field_deg: 31.495 to 6.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.6 to 31 mm
at f/3.3 to 5.98, with a half field of 31.495 to 6.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 3.3 | 31.495 | 1 | 13.6 | 2.09 | 4.91 |
| 2 | 14.15 | 4 | 14.775 | 7.15 | 6.16 | 5.52 | 6.14 |
| 3 | 31 | 5.98 | 6.93 | 13.26 | 1.17 | 12.48 | 5.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.873 | 2.99 | 1.497 / 81.54 | element 1, asphere |
| 2 | -44.414 | d2 | air | asphere |
| 3 | -20.859 | 0.96 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 5.834 | 1.4 | air | asphere |
| 5 | 9.671 | 1.89 | 1.92286 / 20.88 | element 3 |
| 6 | 23.735 | d6 | air |  |
| 7 | infinity | 1.15 | air | stop |
| 8 | 6.858 | 1.98 | 1.68305 / 34.88 | element 4, asphere |
| 9 | -27.454 | 0.16 | air | asphere |
| 10 | 8.422 | 2.18 | 1.72916 / 54.68 | element 5 |
| 11 | -7.642 | 0.74 | 1.84666 / 23.78 | element 6 |
| 12 | 4.259 | d12 | air |  |
| 13 | 15.625 | 2.35 | 1.84666 / 23.78 | element 7 |
| 14 | -63.767 | d14 | air |  |
| 15 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.57 | air |  |
| 17 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.519 | -7.88447E-05 | 1.59276E-06 | -3.3003E-08 | 1.70193E-10 |
| 2 | 0.519 | -8.23664E-05 | 3.02336E-06 | -7.05046E-08 | 5.38822E-10 |
| 3 | 0.519 | 2.05452E-04 | 8.05408E-06 | -3.65123E-07 | 3.68265E-09 |
| 4 | 0.519 | -3.19761E-04 | 1.71624E-05 | -3.30855E-07 | -3.11653E-08 |
| 8 | 0.519 | -4.2379E-04 | -1.2085E-05 | -2.19592E-06 | 1.45923E-07 |
| 9 | 0 | 1.7451E-04 | -2.6792E-05 | 6.90209E-07 | 8.25924E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.15 | mm | 0.0566 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
