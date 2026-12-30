# Zoom lens, 12 elements, 11 to 22 mm, f/3.78 to 5.6

- lens: US8982476B2/example-4
- source: US8982476B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11 to 22
- f_number: 3.78 to 5.6
- half_field_deg: 51.16 to 31.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 11 to 22 mm at f/3.78 to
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

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 11 | 3.78 | 51.16 | 17.69 | 3.66 | 3.62 | 11.27 |
| 2 | 15.5 | 4.49 | 41.39 | 8.89 | 3.02 | 4.26 | 17.83 |
| 3 | 22 | 5.6 | 31.84 | 3 | 1.3 | 5.98 | 28.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.122 | 1.6 | 1.58313 / 59.4 | element 1 |
| 2 | 8.028 | 9.42 | air | asphere |
| 3 | -71.877 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 17.965 | 2.39 | air |  |
| 5 | 22.361 | 3.69 | 1.8 / 29.8 | element 3 |
| 6 | -196.84 | d6 | air |  |
| 7 | -118.088 | 1.92 | 1.48749 / 70.2 | element 4 |
| 8 | -27.338 | 3.5 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 13.335 | 7.54 | 1.48749 / 70.2 | element 5 |
| 11 | -15.343 | 0.8 | 1.834 / 37.2 | element 6 |
| 12 | 26.144 | 0.15 | air |  |
| 13 | 11.701 | 3.99 | 1.497 / 81.5 | element 7 |
| 14 | -17.985 | 0.15 | air |  |
| 15 | -84.127 | 5.08 | 1.74077 / 27.8 | element 8 |
| 16 | -8.398 | 0.8 | 1.854 / 40.4 | element 9 |
| 17 | -59.178 | d17 | air | asphere |
| 18 | 146.634 | 0.8 | 1.834 / 37.2 | element 10 |
| 19 | 23.749 | d19 | air |  |
| 20 | 24.648 | 5.3 | 1.48749 / 70.2 | element 11 |
| 21 | -29.395 | 0.8 | 1.834 / 37.2 | element 12 |
| 22 | -199.614 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.54449 | 6.5936E-06 | 1.3705E-08 | 8.5783E-11 | 9.8148E-12 |
| 17 | 0 | 1.5302E-04 | 1.329E-06 | 4.4175E-09 | 2.4817E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.27 | mm | 0.0451 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.83 | mm | 0.0713 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 22 | mm | 0.088 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.86 | mm | 0.115 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
