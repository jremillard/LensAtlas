# Zoom lens, 6 elements, 6.809 to 19.747 mm, f/3.34 to 5.9

- lens: US7471459B2/example-4
- source: US7471459B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.809 to 19.747
- f_number: 3.34 to 5.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 5 aspheric surfaces. The focal length is 6.809 to 19.747 mm
at f/3.34 to 5.9. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.809 | 3.34 | not given | 10.75 | 5.22 | 1.86 |
| 2 | 11.596 | 4.26 | not given | 4.21 | 5.97 | 3.91 |
| 3 | 19.747 | 5.9 | not given | 0.58 | 6.26 | 8.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.828 | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 7.165 | 0.78 | air |  |
| 3 | 9.148 | 1.52 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 33.352 | d4 | air |  |
| 5 | infinity | -0.18 | air | stop |
| 6 | 4.692 | 1.67 | 1.6779 / 55.34 | element 3, asphere |
| 7 | -12.027 | 0.5 | 2.00069 / 25.46 | element 4 |
| 8 | 77.997 | 2.59 | 1.58313 / 59.38 | element 5 |
| 9 | -55.116 | d9 | air | asphere |
| 10 | -30.436 | 0.8 | 1.50913 / 56.2 | element 6, asphere |
| 11 | 23.726 | d11 | air | asphere |
| 12 | infinity | 0.84 | 1.53996 / 59.45 |  |
| 13 | infinity | 0.26 | air |  |
| 14 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.1568E-04 | -1.45503E-05 | 1.52852E-06 | -4.11662E-08 |
| 6 | 0 | -1.51567E-04 | 5.06933E-05 | -3.20524E-06 | 3.54327E-07 |
| 9 | 0 | 2.49728E-03 | 2.38997E-04 | -1.91765E-05 | 5.71179E-06 |
| 10 | 0 | -5.74352E-03 | -5.59898E-04 | 1.35762E-04 | -3.60148E-06 |
| 11 | 0 | -5.41979E-03 | -2.65317E-04 | 7.68566E-05 | -1.65036E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.809 | mm | 0.0272 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.596 | mm | 0.0464 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 19.747 | mm | 0.079 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
