# Zoom lens, 5 elements, 6.276 to 18.198 mm, f/3.25 to 5.74

- lens: US7471459B2/example-2
- source: US7471459B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.276 to 18.198
- f_number: 3.25 to 5.74
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 5 elements and 3 aspheric surfaces. The focal length is 6.276 to 18.198 mm
at f/3.25 to 5.74. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 6.276 | 3.25 | not given | 11.19 | 3.56 | 4.21 |
| 2 | 10.701 | 4.16 | not given | 4.99 | 4.37 | 6.63 |
| 3 | 18.198 | 5.74 | not given | 1.5 | 4.93 | 11.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -68.489 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 4.409 | 1.19 | air | asphere |
| 3 | 8.039 | 1.67 | 2.00069 / 25.46 | element 2 |
| 4 | 23.572 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 3.689 | 3.79 | 1.497 / 81.54 | element 3, asphere |
| 7 | -10.025 | 1 | 1.84666 / 23.78 | element 4 |
| 8 | -28.095 | d8 | air | asphere |
| 9 | -4.148 | 0.8 | 1.883 / 40.76 | element 5 |
| 10 | -5.287 | d10 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.549 | -1.09327E-04 | -1.4388E-05 | 1.34815E-07 | -5.73863E-09 |
| 6 | -0.795 | 1.48463E-03 | 3.05264E-05 | 1.15726E-05 | -1.32653E-07 |
| 8 | 0 | 2.40186E-03 | 2.76882E-04 | -3.25134E-05 | 9.56196E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.276 | mm | 0.0251 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10.701 | mm | 0.0428 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 18.198 | mm | 0.0728 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
