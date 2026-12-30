# Zoom lens, 9 elements, 6.62 to 44.49 mm, f/3.29 to 5.03

- lens: US7719774B2/example-3
- source: US7719774B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 44.49
- f_number: 3.29 to 5.03
- half_field_deg: 33.705 to 4.885
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.62 to
44.49 mm at f/3.29 to 5.03. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.29 | 33.705 | 0.68 | 13.8 | 2.86 | 5.29 |
| 2 | 17.32 | 4.82 | 12.615 | 6.67 | 8.3 | 11.83 | 3.8 |
| 3 | 44.49 | 5.03 | 4.885 | 13.55 | 1.67 | 13.19 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.013 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 16.672 | 3.11 | 1.6935 / 53.21 | element 2 |
| 3 | -62.378 | d3 | air | asphere |
| 4 | -17.392 | 0.9 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 8.527 | 0.99 | air | asphere |
| 6 | 11.789 | 1.92 | 1.92286 / 18.9 | element 4 |
| 7 | 776.551 | 0.44 | air |  |
| 8 | -24.913 | 0.65 | 1.883 / 40.76 | element 5 |
| 9 | 33.289 | d9 | air |  |
| 10 | infinity | 0.14 | air | stop |
| 11 | 5.015 | 2.2 | 1.497 / 81.54 | element 6, asphere |
| 12 | -14.334 | 0.1 | air | asphere |
| 13 | 7.242 | 1.95 | 1.51633 / 64.14 | element 7 |
| 14 | 26.272 | 0.69 | 1.6668 / 33.05 | element 8 |
| 15 | 3.492 | d15 | air |  |
| 16 | 22.562 | 1.95 | 1.6935 / 53.21 | element 9, asphere |
| 17 | -28.859 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.4006E-05 | -2.13786E-08 | 6.13713E-11 | -3.87157E-13 |
| 4 | 0 | 1.38945E-04 | 2.77606E-06 | -2.502E-08 | -1.2431E-10 |
| 5 | 0 | -2.09641E-04 | 6.71803E-06 | -4.86344E-08 | 3.00306E-09 |
| 11 | 0 | -8.97936E-04 | -1.06205E-05 | -1.06557E-06 | 1.81692E-07 |
| 12 | 0 | 5.00236E-04 | 3.01203E-06 | -8.96053E-07 | 2.69843E-07 |
| 16 | 0 | 3.00774E-04 | -5.89899E-06 | -1.66604E-06 | 5.94373E-08 |
| 17 | 0 | 2.80909E-04 | -2.09921E-05 | -1.17115E-06 | 5.19021E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.709 | mm | 0.0268 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 17.32 | mm | 0.0693 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.278 | mm | 0.0211 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 44.49 | mm | 0.178 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.635 | mm | 0.0222 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 6.74816),
  `bf_3` (calculated 4.70623). The patent means something else, or the number was misread.
