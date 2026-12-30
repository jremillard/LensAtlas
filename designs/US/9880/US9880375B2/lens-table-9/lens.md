# Zoom lens, 12 elements, 2.85 to 9.82 mm, f/1.4 to 2.44

- lens: US9880375B2/lens-table-9
- source: US9880375B2
- example: Lens table 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.85 to 9.82
- f_number: 1.4 to 2.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 2.85 to 9.82 mm
at f/1.4 to 2.44. The table gives 3 positions.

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
| 1 | 2.85 | 1.4 | not given | 20.98 | 8.55 | 0.5 |
| 2 | 5.29 | 1.59 | not given | 7.69 | 3.27 | 3.76 |
| 3 | 9.82 | 2.44 | not given | 0.5 | 0.5 | 9.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.138 | 0.85 | 1.816 / 46.62 | element 1 |
| 2 | 7.781 | 4.56 | air |  |
| 3 | -51.782 | 0.8 | 1.497 / 81.55 | element 2 |
| 4 | 21.674 | 2.61 | air |  |
| 5 | -14.787 | 0.8 | 1.43875 / 94.95 | element 3 |
| 6 | 12.797 | 3.5 | 1.6134 / 44.27 | element 4 |
| 7 | -24.117 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 11.123 | 3.3 | 1.59522 / 67.74 | element 5, asphere |
| 10 | -29.815 | 0.9 | air | asphere |
| 11 | -31.373 | 0.8 | 1.51633 / 64.14 | element 6 |
| 12 | 10.705 | 4.2 | 1.59522 / 67.74 | element 7 |
| 13 | -16.309 | 0.15 | air |  |
| 14 | 23.424 | 0.8 | 1.834 / 37.16 | element 8 |
| 15 | 5.425 | 4.4 | 1.59522 / 67.74 | element 9 |
| 16 | -7.147 | 0.8 | 1.6134 / 44.27 | element 10 |
| 17 | 115.045 | d17 | air | asphere |
| 18 | 33.505 | 0.5 | 1.734 / 51.47 | element 11 |
| 19 | 5.798 | 2.5 | 1.61272 / 58.72 | element 12 |
| 20 | -89.669 | 0.5 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.14 |  |
| 22 | infinity | 2.5 | air |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -8.83781E-05 | -5.35461E-07 | 1.44171E-08 |
| 10 | 0 | 1.45897E-04 | -2.23625E-07 | 2.28924E-08 |
| 17 | 0 | 3.61815E-05 | 2.10254E-06 | -1.12172E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.85 | mm | 0.0114 | printed | lens table of Lens table 9 in text.md |
| f_2 | focal length | position 2 | 5.29 | mm | 0.0212 | printed | lens table of Lens table 9 in text.md |
| f_3 | focal length | position 3 | 9.82 | mm | 0.0393 | printed | lens table of Lens table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field was added in the second check from the text of the patent.
