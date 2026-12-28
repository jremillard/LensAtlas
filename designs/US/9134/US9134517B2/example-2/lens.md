# Zoom lens, 13 elements, 12.61 to 100.94 mm, f/3.9 to 6.6

- lens: US9134517B2/example-2
- source: US9134517B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.61 to 100.94
- f_number: 3.9 to 6.6
- half_field_deg: 45.27 to 6.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 5 aspheric surfaces. The focal length is 12.61 to 100.94 mm at f/3.9
to 6.6, with a half field of 45.27 to 6.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 12.61 | 3.9 | 45.275 | 0.5 | 26.61 | 3.51 | 2.99 |
| 2 | 35.69 | 5.76 | 17.01 | 13.42 | 9.97 | 7.75 | 13.17 |
| 3 | 100.94 | 6.6 | 6.105 | 31.89 | 0.5 | 11.34 | 13.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70 | 2.1 | 1.80518 / 25.42 | element 1 |
| 2 | 41.091 | 0.2 | air |  |
| 3 | 40.884 | 5.71 | 1.497 / 81.61 | element 2 |
| 4 | 376.252 | 0.15 | air |  |
| 5 | 39.039 | 3.69 | 1.72916 / 54.68 | element 3 |
| 6 | 121.18 | d6 | air |  |
| 7 | 106.652 | 0.9 | 1.91082 / 35.25 | element 4 |
| 8 | 10.827 | 6.25 | air |  |
| 9 | -25.875 | 1 | 1.88202 / 37.22 | element 5, asphere |
| 10 | -702.716 | 0.59 | air | asphere |
| 11 | 94.327 | 2.91 | 1.94595 / 17.98 | element 6 |
| 12 | -30.243 | 1.46 | air |  |
| 13 | -16.564 | 0.9 | 1.883 / 40.76 | element 7 |
| 14 | -26.625 | d14 | air |  |
| 15 | 12.852 | 2.85 | 1.58313 / 59.38 | element 8, asphere |
| 16 | -35.669 | 2 | air | asphere |
| 17 | infinity | 2 | air | stop |
| 18 | 34.009 | 0.9 | 1.90366 / 31.32 | element 9 |
| 19 | 8.665 | 3.35 | 1.48749 / 70.23 | element 10 |
| 20 | -18.743 | d20 | air |  |
| 21 | -60.367 | 0.9 | 1.6968 / 55.53 | element 11 |
| 22 | 15.107 | 2.27 | air |  |
| 23 | 68.537 | 1.44 | 1.52542 / 55.78 | element 12, asphere |
| 24 | 83.721 | d24 | air |  |
| 25 | 161.561 | 4.82 | 1.497 / 81.61 | element 13 |
| 26 | -22.366 | 12.84 | air |  |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | -0.43 | -1.55333E-05 | -1.62525E-07 | -6.8152E-10 |
| 10 | 0 | -4.21583E-05 | -1.96327E-07 | -4.65483E-10 |
| 15 | -1.196 | 2.52448E-05 | 1.41837E-07 | -7.3913E-10 |
| 16 | 0 | 7.11443E-05 | -1.39829E-07 | -4.58246E-10 |
| 23 | 0 | 2.16824E-06 | 3.54736E-07 | 2.34083E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.61 | mm | 0.0504 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.275 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 35.69 | mm | 0.143 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.01 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 100.94 | mm | 0.404 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.105 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
