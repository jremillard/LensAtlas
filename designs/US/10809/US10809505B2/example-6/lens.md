# Zoom lens, 8 elements, 3.43 to 13.72 mm, f/2.84 to 4.54

- lens: US10809505B2/example-6
- source: US10809505B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 13.72
- f_number: 2.84 to 4.54
- half_field_deg: 58.53 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 10 aspheric surfaces. The focal length is 3.43 to 13.72 mm at f/2.84 to
4.54, with a half field of 58.53 to 15.55 degrees. The table gives 3 positions.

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
| 1 | 3.43 | 2.84 | 58.53 | 24.27 | 2.45 | 3.8 |
| 2 | 6.86 | 3.72 | 30.73 | 11.3 | 3.25 | 10.78 |
| 3 | 13.72 | 4.54 | 15.555 | 1.5 | 8.8 | 12.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.34 | 1.4 | 1.713 / 53.87 | element 1 |
| 2 | 10 | 6.17 | air |  |
| 3 | -19.848 | 1.6 | 1.53071 / 55.69 | element 2, asphere |
| 4 | 8.7 | 3.8 | air | asphere |
| 5 | 25.37 | 2.35 | 1.63493 / 23.89 | element 3, asphere |
| 6 | -89.673 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.834 | 2.13 | 1.88202 / 37.22 | element 4, asphere |
| 9 | 20622.747 | 1.65 | air | asphere |
| 10 | 23.06 | 0.85 | 2.00069 / 25.46 | element 5 |
| 11 | 5.25 | 2.92 | 1.497 / 81.61 | element 6 |
| 12 | -15.362 | d12 | air |  |
| 13 | 73.314 | 0.85 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 7.92 | d14 | air | asphere |
| 15 | 11.114 | 3.39 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -14.804 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 4.56048E-04 | -5.44367E-06 | 1.69494E-08 |
| 4 | -4.84 | 7.37515E-04 | -7.59233E-06 | 0 |
| 5 | 0 | -1.80249E-04 | -2.13372E-06 | 2.16895E-08 |
| 6 | 0 | -9.89379E-05 | -3.96257E-06 | 3.46357E-08 |
| 8 | 0 | -7.4492E-05 | -1.94917E-07 | 0 |
| 9 | 0 | 1.11034E-04 | -5.22796E-08 | 0 |
| 13 | 0 | -3.89309E-04 | 3.21633E-05 | 0 |
| 14 | 0 | -2.64558E-04 | 2.72722E-05 | 0 |
| 15 | 0 | 3.35144E-04 | 1.62953E-06 | 0 |
| 16 | 0 | 1.24088E-03 | -1.27103E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.53 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 6.86 | mm | 0.0274 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 13.72 | mm | 0.0549 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
