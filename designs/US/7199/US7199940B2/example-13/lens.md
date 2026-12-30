# Zoom lens, 16 elements, 7.31 to 74.15 mm, f/2.73 to 5

- lens: US7199940B2/example-13
- source: US7199940B2
- example: Example 13, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.31 to 74.15
- f_number: 2.73 to 5
- half_field_deg: 39.495 to 4.335
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and one
aspheric surface. The focal length is 7.31 to 74.15 mm at f/2.73 to 5, with a half field of 39.495
to 4.335 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.31 | 2.73 | 39.495 | 2.7953 | 25.5561 | 12.8639 | 5.0135 | 0.986104 |
| 2 | 27.23 | 3.86 | 11.65 | 30.3814 | 8.6466 | 3.9223 | 21.9932 | 0.9862 |
| 3 | 74.15 | 5 | 4.335 | 48.0353 | 2.6048 | 2.8261 | 36.346 | 0.986417 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.6867 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 67.8325 | 7.05 | 1.6968 / 55.53 | element 2 |
| 3 | 5219.0416 | 0.1 | air |  |
| 4 | 49.8182 | 5.85 | 1.49782 / 82.52 | element 3 |
| 5 | 151.8211 | d5 | air |  |
| 6 | 60.2359 | 1.2 | 1.83481 / 42.71 | element 4 |
| 7 | 11.4013 | 5 | air |  |
| 8 | -44.0857 | 1.2 | 1.804 / 46.57 | element 5 |
| 9 | 22.0419 | 1.4 | air |  |
| 10 | 19.3196 | 4.05 | 1.84666 / 23.78 | element 6 |
| 11 | -32.2769 | 0.5 | air |  |
| 12 | -22.2314 | 0.8 | 1.804 / 46.57 | element 7 |
| 13 | 78.4505 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 30.2774 | 0.8 | 1.8061 / 40.92 | element 8 |
| 16 | 16.9537 | 3.2 | 1.49782 / 82.52 | element 9 |
| 17 | -38.4719 | 1 | air |  |
| 18 | 20.0239 | 3.25 | 1.48749 / 70.23 | element 10 |
| 19 | -16.3449 | 0.9 | 1.56384 / 60.66 | element 11 |
| 20 | 40.4349 | d20 | air |  |
| 21 | 33.8057 | 4.05 | 1.58913 / 61.25 | element 12 |
| 22 | -31.5525 | 0.1 | air | asphere |
| 23 | 13.5 | 3.4 | 1.618 / 63.33 | element 13 |
| 24 | -97.1544 | 1.1 | 1.7495 / 35.28 | element 14 |
| 25 | 10.7948 | d25 | air |  |
| 26 | 19.6813 | 3.5 | 1.497 / 81.54 | element 15 |
| 27 | 123.6358 | 2 | 1.80518 / 25.42 | element 16 |
| 28 | 100.0002 | 4.1093 | air |  |
| 29 | infinity | 1.72 | 1.54437 / 70.51 |  |
| 30 | infinity | 0.96 | air |  |
| 31 | infinity | 0.5 | 1.5168 / 64.19 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 5.5279 | 4.8222E-05 | -2.9856E-08 | 3.3439E-09 | -2.5394E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.31 | mm | 0.0292 | printed | lens table of Example 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99 | mm | 0.006 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 27.23 | mm | 0.109 | printed | lens table of Example 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99 | mm | 0.0136 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 74.15 | mm | 0.297 | printed | lens table of Example 13 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99 | mm | 0.0371 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
