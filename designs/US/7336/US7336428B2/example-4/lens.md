# Zoom lens, 8 elements, 4.46 to 18.274 mm, f/2.8 to 4.8

- lens: US7336428B2/example-4
- source: US7336428B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.46 to 18.274
- f_number: 2.8 to 4.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 4.46 to
18.274 mm at f/2.8 to 4.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.46 | 2.8 | not given | 26.31 | 5.71 | 3.41 |
| 2 | 9.095 | 3.67 | not given | 10.64 | 13.58 | 2.53 |
| 3 | 18.274 | 4.8 | not given | 2.46 | 26.94 | 2.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.056 | 1.43 | 1.7725 / 49.6 | element 1 |
| 2 | 9.38 | 2.15 | air |  |
| 3 | 16.015 | 1.44 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 8.193 | 2.98 | air | asphere |
| 5 | 16.12 | 2.94 | 1.84666 / 23.78 | element 3 |
| 6 | 45.014 | d6 | air |  |
| 7 | infinity | 0.47 | air | stop |
| 8 | 14.773 | 1.86 | 1.7433 / 49.33 | element 4, asphere |
| 9 | -994.295 | 0.33 | air |  |
| 10 | 13.147 | 2.82 | 1.7725 / 49.6 | element 5 |
| 11 | 72.079 | 2.42 | 1.84666 / 23.78 | element 6 |
| 12 | 8.13 | 0.66 | air |  |
| 13 | 29.342 | 1.71 | 1.48749 / 70.23 | element 7 |
| 14 | -16.09 | d14 | air |  |
| 15 | 25.866 | 2.62 | 1.497 / 81.54 | element 8, asphere |
| 16 | -21.997 | d16 | air | asphere |
| 17 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.44 | air |  |
| 19 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.593 | -5.21721E-05 | 1.35472E-05 | -1.60073E-07 | 8.18893E-10 |
| 4 | -0.267 | -5.36622E-04 | 1.87785E-05 | -2.34186E-07 | 6.47476E-10 |
| 8 | -2.764 | 3.65365E-05 | 1.70796E-06 | -1.47291E-07 | 4.47653E-09 |
| 15 | 31.103 | -5.88505E-04 | 5.86985E-06 | -6.62903E-07 | 3.27987E-09 |
| 16 | -3.969 | -6.53373E-04 | 9.42874E-05 | -6.79301E-06 | 1.91081E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.46 | mm | 0.0178 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 9.095 | mm | 0.0364 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 18.274 | mm | 0.0731 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
