# Zoom lens, 6 elements, 6.812 to 19.749 mm, f/3.33 to 5.8

- lens: US7471459B2/example-5
- source: US7471459B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.812 to 19.749
- f_number: 3.33 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 6 aspheric surfaces. The focal length is 6.812 to 19.749 mm
at f/3.33 to 5.8. The table gives 3 positions.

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
| 1 | 6.812 | 3.33 | not given | 12.84 | 3.15 | 3.85 |
| 2 | 11.596 | 4.32 | not given | 5.76 | 2.84 | 7.17 |
| 3 | 19.749 | 5.8 | not given | 0.92 | 3.65 | 10.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -123.809 | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 6.941 | 0.99 | air |  |
| 3 | 9.801 | 1.63 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 29.771 | d4 | air | asphere |
| 5 | infinity | -0.52 | air | stop |
| 6 | 3.591 | 1.97 | 1.497 / 81.54 | element 3, asphere |
| 7 | -23.495 | 0.5 | 1.92286 / 18.9 | element 4 |
| 8 | -93.239 | 1.79 | 1.51633 / 64.14 | element 5 |
| 9 | -160.642 | d9 | air | asphere |
| 10 | -16.79 | 0.8 | 1.50913 / 56.2 | element 6, asphere |
| 11 | 22.686 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.75036E-04 | -3.0784E-05 | 1.58082E-06 | -3.2907E-08 |
| 4 | 0 | -3.71542E-04 | -3.4321E-05 | 2.04735E-06 | -5.01217E-08 |
| 6 | 0 | -4.17928E-04 | 2.46517E-05 | 2.80412E-06 | -3.23125E-07 |
| 9 | 0 | 4.85479E-03 | 4.60043E-04 | -8.22251E-06 | 1.98515E-05 |
| 10 | 0 | -2.4764E-03 | -2.34974E-04 | 1.8885E-04 | -1.61128E-05 |
| 11 | 0 | -1.93357E-03 | -1.52885E-04 | 1.29934E-04 | -1.10625E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.812 | mm | 0.0272 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 11.596 | mm | 0.0464 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 19.749 | mm | 0.079 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
