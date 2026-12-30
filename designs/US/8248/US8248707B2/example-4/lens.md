# Zoom lens, 12 elements, 4.79 to 94.49 mm, f/1.65 to 3.5

- lens: US8248707B2/example-4
- source: US8248707B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 94.49
- f_number: 1.65 to 3.5
- half_field_deg: 33.5 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.79 to 94.49 mm at
f/1.65 to 3.5, with a half field of 33.5 to 1.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.79 | 1.65 | 33.5 | 0.67 | 25.24 | 7.51 | 6.84 |
| 2 | 35.47 | 3.17 | 4.8 | 20.22 | 5.7 | 2.66 | 11.69 |
| 3 | 94.49 | 3.5 | 1.8 | 24.51 | 1.4 | 12.94 | 1.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.792 | 1.6 | 1.84666 / 23.9 | element 1 |
| 2 | 25.828 | 7.13 | 1.60311 / 60.6 | element 2 |
| 3 | -899.45 | 0.2 | air |  |
| 4 | 25.404 | 3.62 | 1.804 / 46.6 | element 3 |
| 5 | 75.745 | d5 | air |  |
| 6 | 64.274 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 6.355 | 1.87 | air |  |
| 8 | 17.714 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 11.146 | 1.7 | air |  |
| 10 | -25.447 | 0.6 | 1.7725 / 49.6 | element 6 |
| 11 | 30.421 | 0.3 | air |  |
| 12 | 13.847 | 1.66 | 1.94595 / 18 | element 7 |
| 13 | 78.491 | d13 | air |  |
| 14 | infinity | 1.3 | air | stop |
| 15 | 10.133 | 3.36 | 1.58313 / 59.4 | element 8, asphere |
| 16 | 86.836 | 2.44 | air |  |
| 17 | -74.636 | 0.65 | 1.84666 / 23.9 | element 9 |
| 18 | 36.631 | 0.58 | air |  |
| 19 | 57.105 | 1.56 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -42.525 | d20 | air |  |
| 21 | 17.183 | 3.58 | 1.51633 / 64.1 | element 11 |
| 22 | -9.574 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | -15.67 | d23 | air |  |
| 24 | infinity | 2.25 | 1.51633 / 64.1 |  |
| 25 | infinity | 4.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.950879 | 1.22186E-04 | 1.18292E-06 | -1.8537E-09 | 3.29077E-10 |
| 19 | 36.2611 | -3.00814E-04 | -1.55891E-06 | -6.72189E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.0192 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.34 | mm | 0.0494 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35.47 | mm | 0.142 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.19 | mm | 0.0688 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 94.49 | mm | 0.378 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.91 | mm | 0.0472 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
