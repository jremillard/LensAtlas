# Zoom lens, 8 elements, 14.285 to 41.09 mm, f/3.64 to 5.8

- lens: US8582212B2/example-2-1
- source: US8582212B2
- example: Example 2-1, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.285 to 41.09
- f_number: 3.64 to 5.8
- half_field_deg: 40.84 to 14.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 8 elements and 6 aspheric surfaces. The focal length is 14.285 to 41.09 mm at
f/3.64 to 5.8, with a half field of 40.84 to 14.89 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 14.285 | 3.64 | 40.84 | 28.665 | 2 | 6.796 |
| 2 | 24.237 | 4.5 | 24.71 | 11.68 | 4.542 | 13.962 |
| 3 | 41.09 | 5.8 | 14.89 | 3.233 | 5.021 | 33.612 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.221 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 12.156 | 4.833 | air |  |
| 3 | 596.814 | 2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 38.298 | 1.66 | air | asphere |
| 5 | 22.269 | 2.24 | 1.84666 / 23.78 | element 3 |
| 6 | 44.102 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 17.075 | 3.623 | 1.58313 / 59.46 | element 4, asphere |
| 9 | -36.072 | 2.69 | air | asphere |
| 10 | 69.903 | 1.194 | 1.80518 / 25.42 | element 5 |
| 11 | 18.154 | 1.204 | air |  |
| 12 | infinity | 3.197 | 1.497 / 81.54 | element 6 |
| 13 | -13.7 | d13 | air |  |
| 14 | -2946.455 | 1.779 | 1.52542 / 55.78 | element 7, asphere |
| 15 | 25.052 | d15 | air | asphere |
| 16 | -115.378 | 3.32 | 1.48749 / 70.23 | element 8 |
| 17 | -35.511 | 15.907 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -351.3695 | 5.6281E-05 | -1.5969E-07 | 1.6724E-09 | -1.7698E-11 |
| 4 | 6.5165 | 1.393E-05 | -2.5816E-07 | 2.5151E-11 | -2.2224E-11 |
| 8 | 0 | -5.3759E-05 | -6.4826E-07 | 1.4027E-08 | -4.0383E-10 |
| 9 | 0 | 4.2907E-05 | -5.0492E-07 | 7.7123E-09 | -3.2023E-10 |
| 14 | 539.3619 | 9.0888E-06 | -1.3901E-07 | 4.0463E-08 | -5.3585E-10 |
| 15 | -6.907 | 7.6097E-05 | -2.7093E-07 | 3.8636E-08 | -5.2598E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.285 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 19.379 | mm | 0.0775 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.84 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.237 | mm | 0.0969 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.39 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 41.09 | mm | 0.164 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 19.305 | mm | 0.0772 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
