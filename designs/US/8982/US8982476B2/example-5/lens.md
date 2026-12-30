# Zoom lens, 12 elements, 11 to 22 mm, f/3.75 to 5.6

- lens: US8982476B2/example-5
- source: US8982476B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11 to 22
- f_number: 3.75 to 5.6
- half_field_deg: 51.16 to 31.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 11 to 22 mm at f/3.75 to
5.6, with a half field of 51.16 to 31.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 11 | 3.75 | 51.16 | 18.95 | 3.18 | 4.32 |
| 2 | 15.5 | 4.51 | 41.39 | 9.75 | 2.23 | 12.88 |
| 3 | 22 | 5.6 | 31.84 | 3 | 1.3 | 25.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.85 | 1.6 | 1.58313 / 59.4 | element 1 |
| 2 | 8.285 | 10.06 | air | asphere |
| 3 | -60.286 | 1.2 | 1.72916 / 54.7 | element 2 |
| 4 | 19.148 | 1.61 | air |  |
| 5 | 23.684 | 4.13 | 1.91082 / 35.3 | element 3 |
| 6 | -122.962 | d6 | air |  |
| 7 | 273.075 | 1.79 | 1.804 / 46.6 | element 4 |
| 8 | -60.345 | 3.5 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 13.521 | 3.59 | 1.497 / 81.5 | element 5 |
| 11 | -16.809 | 0.8 | 1.883 / 40.8 | element 6 |
| 12 | 16.281 | 0.15 | air |  |
| 13 | 13.245 | 2.7 | 1.58313 / 59.4 | element 7 |
| 14 | -22.565 | 0.15 | air | asphere |
| 15 | 438.452 | 0.8 | 1.883 / 40.8 | element 8 |
| 16 | 8.948 | 5.97 | 1.66998 / 39.3 | element 9 |
| 17 | -14.546 | d17 | air |  |
| 18 | 57.281 | 0.8 | 1.834 / 37.2 | element 10 |
| 19 | 17.781 | d19 | air |  |
| 20 | 149.796 | 3.32 | 1.48749 / 70.2 | element 11 |
| 21 | -38.337 | 0.8 | 1.8 / 29.8 | element 12 |
| 22 | -87.392 | 16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|
| 2 | -0.80765 | 4.7393E-05 | 1.2777E-07 | 9.2378E-10 | 8.014E-12 |
| 14 | 0 | 1.2892E-04 | 1.0224E-07 | -9.3803E-09 | -9.8935E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16 | mm | 0.064 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16 | mm | 0.064 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 22 | mm | 0.088 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16 | mm | 0.064 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
