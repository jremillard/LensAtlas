# Zoom lens, 9 elements, 6.81 to 19.654 mm, f/3.5 to 5

- lens: US7372635B2/example-2
- source: US7372635B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.81 to 19.654
- f_number: 3.5 to 5
- half_field_deg: 30.5 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Optical path bending type zoom lens system and
image taking apparatus including the same". It has 9 elements and 6 aspheric surfaces. The focal
length is 6.81 to 19.654 mm at f/3.5 to 5. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.81 | 3.5 | 30.5 | 0.6 | 5.62 | 7.5 | 2.5 | 3.6 |
| 2 | 11.526 | 3.95 | 18 | 3.35 | 2.87 | 4.85 | 5.24 | 3.51 |
| 3 | 19.654 | 5 | 10.8 | 5.19 | 1.03 | 1.03 | 9.6 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.883 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 9.863 | 1.75 | air |  |
| 3 | infinity | 7.4 | 1.801 / 34.9 |  |
| 4 | infinity | 0.16 | air |  |
| 5 | 14.947 | 2.67 | 1.77933 / 45.68 | element 2, asphere |
| 6 | -14.846 | d6 | air | asphere |
| 7 | -39.26 | 0.8 | 1.883 / 40.76 | element 3 |
| 8 | 17.909 | 0.73 | air |  |
| 9 | -18.959 | 0.7 | 1.87765 / 40.94 | element 4 |
| 10 | 11.087 | 1.7 | 1.92286 / 20.88 | element 5 |
| 11 | -122.735 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.9 | 3.68 | 1.589 / 61.2 | element 6, asphere |
| 14 | -18.676 | 0.15 | air | asphere |
| 15 | 8.53 | 4.35 | 1.497 / 81.6 | element 7 |
| 16 | -27.187 | 0.73 | 1.84666 / 23.78 | element 8 |
| 17 | 4.74 | d17 | air |  |
| 18 | 16.474 | 2.3 | 1.497 / 81.54 | element 9, asphere |
| 19 | -13.74 | d19 | air | asphere |
| 20 | infinity | 0.88 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.89 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -9.52388E-05 | 5.55144E-06 | -3.08535E-07 | 5.48257E-09 |
| 6 | 0 | 3.22716E-05 | 4.78631E-06 | -2.53119E-07 | 4.52425E-09 |
| 13 | 0 | -4.91485E-05 | -7.61719E-06 | 1.21791E-06 | -4.15023E-08 |
| 14 | 0 | 4.0596E-04 | 5.8535E-07 | 8.56264E-07 | -3.18996E-08 |
| 18 | 0 | 6.29854E-04 | -3.03281E-05 | 4.96221E-07 | -5.27261E-08 |
| 19 | 0 | 5.31709E-04 | -1.74744E-06 | -1.63257E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.81 | mm | 0.0272 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.526 | mm | 0.0461 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 19.654 | mm | 0.0786 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
