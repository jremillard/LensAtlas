# Zoom lens, 9 elements, 6.19 to 59.17 mm, f/3.4 to 5.98

- lens: US7706082B2/example-1
- source: US7706082B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.19 to 59.17
- f_number: 3.4 to 5.98
- half_field_deg: 35.765 to 3.745
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.19 to 59.17 mm at f/3.4
to 5.98, with a half field of 35.765 to 3.745 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.19 | 3.4 | 35.765 | 0.42 | 15.15 | 3.19 | 5.56 |
| 2 | 11.52 | 4.5 | 18.65 | 5.59 | 11.65 | 9.94 | 4.35 |
| 3 | 19.2 | 4.62 | 11.21 | 10.65 | 8.85 | 13.35 | 4.23 |
| 4 | 34.43 | 5.44 | 6.375 | 14.99 | 5.53 | 17.77 | 4.01 |
| 5 | 59.17 | 5.98 | 3.745 | 18.51 | 1.79 | 20.34 | 3.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.512 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 22.705 | 2.85 | 1.7725 / 49.6 | element 2 |
| 3 | -92.631 | d3 | air | asphere |
| 4 | -65.74 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 9.778 | 1.44 | air | asphere |
| 6 | 75.378 | 1.96 | 1.94595 / 17.98 | element 4 |
| 7 | -17.222 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 21.226 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.101 | 2.31 | 1.497 / 81.54 | element 6, asphere |
| 11 | -20.661 | 0.1 | air | asphere |
| 12 | 6.489 | 1.51 | 1.7725 / 49.6 | element 7 |
| 13 | 7.268 | 0.8 | 2.00068 / 25.47 | element 8 |
| 14 | 3.697 | d14 | air |  |
| 15 | 41.6 | 2.32 | 1.7433 / 49.33 | element 9 |
| 16 | -18.336 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.6639E-06 | 2.45442E-09 | -5.20696E-11 | 0 |
| 4 | 0 | -5.97566E-05 | 1.06956E-06 | 7.25717E-08 | -1.2815E-09 |
| 5 | 0.872 | 1.38127E-04 | 8.41991E-06 | -1.79172E-07 | 1.55041E-08 |
| 8 | 0 | -4.34213E-04 | -5.44693E-06 | 1.98968E-07 | -7.67121E-09 |
| 10 | 0 | -5.41691E-04 | 8.07223E-06 | -8.66528E-07 | 3.04638E-07 |
| 11 | 0 | 6.94786E-04 | 3.34028E-05 | -1.71747E-06 | 5.44508E-07 |
| 16 | 0 | 3.01173E-05 | -7.6111E-06 | 3.34259E-07 | -4.98513E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.19 | mm | 0.0248 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.52 | mm | 0.0461 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 19.2 | mm | 0.0768 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 34.43 | mm | 0.138 | printed | lens table of Example 1 in text.md |
| f_5 | focal length | position 5 | 59.17 | mm | 0.237 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.07 | mm | 0.0283 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 35.765 deg, position 1 | 3.88 | mm | 0.0776 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.66 | mm | 0.0226 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
