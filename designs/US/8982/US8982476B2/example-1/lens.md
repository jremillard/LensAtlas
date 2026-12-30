# Zoom lens, 13 elements, 11 to 22 mm, f/4 to 5.6

- lens: US8982476B2/example-1
- source: US8982476B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11 to 22
- f_number: 4 to 5.6
- half_field_deg: 51.16 to 31.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and one aspheric surface. The focal length is 11 to 22 mm at f/4 to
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

| position | focal length | F-number | half field (deg) | d6 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 11 | 4 | 51.16 | 20.48 | 1.3 | 7.77 | 11.06 |
| 2 | 15.5 | 4.6 | 41.39 | 10.13 | 1.73 | 7.34 | 16.81 |
| 3 | 22 | 5.6 | 31.84 | 3 | 1.9 | 7.17 | 25.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.452 | 2.3 | 1.7725 / 49.6 | element 1 |
| 2 | 8.896 | 8.59 | air | asphere |
| 3 | -64.867 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 19.876 | 2.78 | air |  |
| 5 | 25.154 | 3.91 | 1.738 / 32.3 | element 3 |
| 6 | -83.477 | d6 | air |  |
| 7 | -94.28 | 1.21 | 1.834 / 37.2 | element 4 |
| 8 | -36.82 | 3.5 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 12.993 | 4.68 | 1.51823 / 58.9 | element 5 |
| 11 | -10.954 | 0.8 | 1.834 / 37.2 | element 6 |
| 12 | 19.514 | 0.4 | air |  |
| 13 | 13.843 | 4.02 | 1.48749 / 70.2 | element 7 |
| 14 | -13.973 | 0.15 | air |  |
| 15 | -63.398 | 3.49 | 1.76182 / 26.5 | element 8 |
| 16 | -8.985 | 0.8 | 1.834 / 37.2 | element 9 |
| 17 | -25.03 | 0.15 | air |  |
| 18 | 30.854 | 5.63 | 1.497 / 81.5 | element 10 |
| 19 | -8.1 | 0.8 | 1.883 / 40.8 | element 11 |
| 20 | -43.415 | d20 | air |  |
| 21 | 62.117 | 0.8 | 1.834 / 37.2 | element 12 |
| 22 | 16.329 | d22 | air |  |
| 23 | 50.797 | 2.55 | 1.48749 / 70.2 | element 13 |
| 24 | -419.766 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 | A11 |
|---|---|---|---|---|---|
| 2 | -0.47384 | 7.343E-06 | -1.2623E-07 | 1.8138E-09 | -9.1816E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.06 | mm | 0.0442 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.81 | mm | 0.0672 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 22 | mm | 0.088 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.49 | mm | 0.102 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
