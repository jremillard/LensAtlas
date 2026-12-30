# Zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.87 to 6

- lens: US7576924B2/example-3
- source: US7576924B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 22.2
- f_number: 2.87 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system and image pickup
apparatus using the same". It has 6 elements and 5 aspheric surfaces. The focal length is 5.8 to
22.2 mm at f/2.87 to 6. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 5.8 | 2.87 | not given | 16.92 | 1.3 |
| 2 | 11.5 | 3.95 | not given | 6.58 | 5.58 |
| 3 | 22.2 | 6 | not given | 1.5 | 13.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.383 | 0.7 | 1.883 / 40.76 | element 1, asphere |
| 2 | 5.89 | 1.56 | air | asphere |
| 3 | 11.638 | 1.65 | 2.00069 / 25.46 | element 2 |
| 4 | 57.232 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.463 | 2.4 | 1.51633 / 64.14 | element 3, asphere |
| 7 | 11.223 | 0.67 | 1.90366 / 31.32 | element 4 |
| 8 | 4.087 | 2.15 | 1.62263 / 58.16 | element 5 |
| 9 | -24.552 | 6.58 | air | asphere |
| 10 | -4.325 | 1 | 1.497 / 81.54 | element 6, asphere |
| 11 | -7.022 | d11 | air |  |
| 12 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.86177E-04 | 3.49915E-05 | -8.92496E-07 | 7.70146E-09 |
| 2 | 0 | -1.1673E-03 | 2.84379E-05 | -5.33001E-07 | -2.27002E-08 |
| 6 | -0.283 | -1.35309E-04 | -1.18513E-05 | 1.57049E-06 | 0 |
| 9 | 4.195 | 1.17101E-03 | 1.48471E-05 | 2.11731E-06 | 8.03233E-07 |
| 10 | -0.255 | -2.6611E-04 | -2.67356E-05 | -7.26593E-07 | -1.73717E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.03 | mm | 0.0121 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.31 | mm | 0.0292 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.34 | mm | 0.0614 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
