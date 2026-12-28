# Zoom lens, 8 elements, 3.43 to 13.72 mm, f/2.86 to 4.55

- lens: US10809505B2/example-8
- source: US10809505B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 13.72
- f_number: 2.86 to 4.55
- half_field_deg: 58.35 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 8 aspheric surfaces. The focal length is 3.43 to 13.72 mm at f/2.86 to
4.55, with a half field of 58.35 to 15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.43 | 2.86 | 58.35 | 23.62 | 2.4 | 3.8 |
| 2 | 6.86 | 3.83 | 30.6 | 10.01 | 5.05 | 6.87 |
| 3 | 13.72 | 4.55 | 15.555 | 1.5 | 17.21 | 3.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.542 | 1.4 | 1.8515 / 40.78 | element 1 |
| 2 | 10 | 6.46 | air |  |
| 3 | -25.27 | 1.4 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 8.7 | 3.48 | air | asphere |
| 5 | 17.547 | 1.86 | 1.92286 / 18.9 | element 3 |
| 6 | 38.166 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.002 | 2.81 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -64.968 | 1.51 | air | asphere |
| 10 | 53.322 | 0.85 | 1.90366 / 31.32 | element 5 |
| 11 | 5.167 | 2.5 | 1.497 / 81.61 | element 6 |
| 12 | -13.919 | d12 | air |  |
| 13 | 10.225 | 0.85 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 6.02 | d14 | air | asphere |
| 15 | 10.679 | 2.19 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -48.044 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.35939E-04 | -7.45935E-06 | 4.4285E-08 | 0 |
| 4 | 0 | 1.70613E-04 | -2.51674E-06 | -2.21655E-07 | 2.75944E-09 |
| 8 | 0 | -1.32021E-04 | 7.14849E-07 | 0 | 0 |
| 9 | 0 | 1.52985E-04 | 1.41879E-06 | 0 | 0 |
| 13 | 0 | -2.25996E-03 | 6.34913E-05 | 0 | 0 |
| 14 | 0 | -2.72435E-03 | 5.56598E-05 | 0 | 0 |
| 15 | 0 | 7.7435E-04 | -2.83005E-06 | 0 | 0 |
| 16 | 0 | 1.66781E-03 | -1.33649E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.35 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 6.86 | mm | 0.0274 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 13.72 | mm | 0.0549 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
