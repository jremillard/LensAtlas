# Zoom lens, 6 elements, 6.108 to 17.644 mm, f/3.24 to 5.65

- lens: US7471459B2/example-14
- source: US7471459B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.108 to 17.644
- f_number: 3.24 to 5.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.108 to 17.644 mm
at f/3.24 to 5.65. The table gives 3 positions.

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
| 1 | 6.108 | 3.24 | not given | 10.68 | 3.68 | 4.04 |
| 2 | 11.768 | 4.42 | not given | 3.49 | 3.69 | 8.76 |
| 3 | 17.644 | 5.65 | not given | 0.9 | 3.68 | 13.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.726 | 0.5 | 1.6935 / 53.21 | element 1 |
| 2 | 4.746 | 1.96 | air |  |
| 3 | 12.885 | 1.36 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 25.844 | d4 | air | asphere |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.943 | 3.04 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 25.95 | 0.5 | 1.71736 / 29.52 | element 4 |
| 8 | 3.545 | 1.57 | 1.51633 / 64.14 | element 5 |
| 9 | -140.225 | d9 | air | asphere |
| 10 | 36.103 | 1.08 | 1.58393 / 30.21 | element 6 |
| 11 | 157.196 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 2.135 | -3.15464E-04 | -1.04123E-05 | -2.90693E-07 |
| 4 | -1.605 | -6.13441E-04 | -1.89803E-05 | -5.74661E-07 |
| 6 | -1.07 | 9.28135E-04 | 1.60749E-05 | 9.55801E-07 |
| 9 | 0 | 2.77025E-03 | 8.45677E-05 | 2.817E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.108 | mm | 0.0244 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 11.768 | mm | 0.0471 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 17.644 | mm | 0.0706 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
