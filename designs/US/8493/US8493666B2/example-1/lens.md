# Zoom lens, 13 elements, 3.61 to 147 mm, f/2.44 to 5.88

- lens: US8493666B2/example-1
- source: US8493666B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.61 to 147
- f_number: 2.44 to 5.88
- half_field_deg: 42.03 to 1.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with
zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 3.61 to 147 mm at f/2.44
to 5.88, with a half field of 42.03 to 1.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.61 | 2.44 | 42.03 | 0.5 | 28.1 | 14.64 | 1.79 | 3.94 | 7.77 |
| 2 | 12.74 | 3.73 | 16.92 | 18.88 | 10.78 | 1.53 | 5.13 | 5.39 | 15.2 |
| 3 | 147 | 5.88 | 1.51 | 72.12 | 0.99 | 2.04 | 18 | 17.68 | 7.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.336 | 1.2 | 1.8061 / 33.3 | element 1 |
| 2 | 56.017 | 6.4 | 1.59282 / 68.6 | element 2 |
| 3 | -363.559 | 0.18 | air |  |
| 4 | 47.435 | 3.1 | 1.59282 / 68.6 | element 3 |
| 5 | 108.741 | d5 | air |  |
| 6 | 135.649 | 0.7 | 1.883 / 40.8 | element 4, asphere |
| 7 | 8.307 | 6.08 | air | asphere |
| 8 | -32.885 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 27.488 | 0.2 | air |  |
| 10 | 18.026 | 1.9 | 1.92286 / 18.9 | element 6 |
| 11 | 121.04 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.867 | 3.9 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -61.033 | 1.04 | air | asphere |
| 15 | 45.528 | 0.6 | 1.64769 / 33.8 | element 8 |
| 16 | 10.04 | 0.34 | air |  |
| 17 | 13.322 | 0.7 | 1.804 / 46.6 | element 9 |
| 18 | 8.552 | 2.55 | 1.48749 / 70.2 | element 10 |
| 19 | -25.961 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 49.5 | 0.7 | 1.48749 / 70.2 | element 11 |
| 22 | 16.154 | d22 | air |  |
| 23 | 18.82 | 2.65 | 1.7859 / 44.2 | element 12 |
| 24 | -31.873 | 0.6 | 1.94595 / 18 | element 13 |
| 25 | -356.488 | d25 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 36.816 | 1.51224E-05 | -1.40667E-08 | -3.11437E-12 | 0 |
| 7 | 0.00280854 | -5.61496E-07 | -3.71099E-07 | 3.93714E-10 | 0 |
| 13 | -0.308184 | -6.13413E-05 | -1.82144E-07 | -8.15076E-09 | 2.62605E-10 |
| 14 | 0.199608 | 3.91461E-05 | -1.66528E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.61 | mm | 0.0144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12.74 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
