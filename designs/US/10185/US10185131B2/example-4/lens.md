# Zoom lens, 9 elements, 14.27 to 41.18 mm, f/3.55 to 5.96

- lens: US10185131B2/example-4
- source: US10185131B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.27 to 41.18
- f_number: 3.55 to 5.96
- half_field_deg: 41.7 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 14.27 to
41.18 mm at f/3.55 to 5.96, with a half field of 41.7 to 15.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 14.27 | 3.55 | 41.7 | 16.74 | 4.74 | 2.21 |
| 2 | 24.24 | 4.61 | 24.97 | 6.21 | 3.87 | 9.35 |
| 3 | 41.18 | 5.96 | 15.1 | 0.7 | 1.85 | 23.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.218 | 0.9 | 1.83481 / 42.71 | element 1 |
| 2 | 12.968 | 3.94 | air |  |
| 3 | -46.843 | 0.8 | 1.744 / 44.78 | element 2 |
| 4 | -175.156 | 0.3 | air |  |
| 5 | 21.108 | 2.23 | 1.84666 / 23.78 | element 3 |
| 6 | 52.526 | d6 | air |  |
| 7 | 11.043 | 3.28 | 1.7432 / 49.34 | element 4, asphere |
| 8 | -34.008 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 45.295 | 0.8 | 1.90366 / 31.32 | element 5 |
| 11 | 6.269 | 2.67 | 1.497 / 81.61 | element 6 |
| 12 | 23.223 | 0.7 | air |  |
| 13 | -40 | 1.37 | 1.55332 / 71.68 | element 7, asphere |
| 14 | -10.491 | d14 | air | asphere |
| 15 | -18.748 | 2.28 | 1.63493 / 23.9 | element 8, asphere |
| 16 | -11.691 | 2.43 | air |  |
| 17 | -7.378 | 1 | 1.53071 / 55.69 | element 9 |
| 18 | -36.701 | d18 | air | asphere |
| 19 | infinity | 4 | 1.51633 / 64.14 |  |
| 20 | infinity | 2.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -0.355 | -7.41084E-05 | -1.24732E-07 |
| 8 | 0 | 9.61924E-05 | 0 |
| 13 | 0 | 1.66347E-04 | 1.7032E-05 |
| 14 | 0 | 6.32014E-05 | 1.17813E-05 |
| 15 | 0 | 7.21867E-05 | 1.64539E-06 |
| 18 | 0 | -4.12494E-05 | 1.00733E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.27 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.7 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 41.18 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
