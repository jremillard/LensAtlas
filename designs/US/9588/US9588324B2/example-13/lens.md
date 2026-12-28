# Zoom lens, 12 elements, 14.4 to 41.47 mm, f/3.63 to 5.78

- lens: US9588324B2/example-13
- source: US9588324B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 41.47
- f_number: 3.63 to 5.78
- half_field_deg: 39.65 to 14.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 4 aspheric surfaces. The focal length is 14.4 to 41.47 mm at f/3.63 to
5.78, with a half field of 39.65 to 14.61 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 3.63 | 39.65 | 0.5 | 4.06 | 10.35 | 8.99 | 0.5 |
| 2 | 24.1 | 4.6 | 24.22 | 2.46 | 4.85 | 4.95 | 8.56 | 6.56 |
| 3 | 41.47 | 5.78 | 14.605 | 3.65 | 5.7 | 1.5 | 8.09 | 17.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.621 | 0.7 | 1.94595 / 17.98 | element 1 |
| 2 | 28.115 | 3.88 | 1.72916 / 54.68 | element 2 |
| 3 | -111.239 | d3 | air |  |
| 4 | -91.283 | 0.7 | 1.91082 / 35.25 | element 3 |
| 5 | 15.638 | 4.06 | air |  |
| 6 | 222.881 | 0.7 | 1.8061 / 40.92 | element 4, asphere |
| 7 | 41.464 | 0.5 | air | asphere |
| 8 | 21.455 | 3.92 | 1.92286 / 20.88 | element 5 |
| 9 | -45.762 | d9 | air |  |
| 10 | -18.557 | 0.9 | 1.7432 / 49.34 | element 6, asphere |
| 11 | 297.27 | d11 | air |  |
| 12 | 14.303 | 2.38 | 1.55332 / 71.68 | element 7 |
| 13 | -46.278 | 0.5 | air |  |
| 14 | 13.467 | 2.65 | 1.497 / 81.61 | element 8 |
| 15 | -21.031 | 0.7 | 1.90366 / 31.32 | element 9 |
| 16 | 79.439 | 1 | air |  |
| 17 | infinity | 3.12 | air | stop |
| 18 | 21.799 | 4.5 | 1.58313 / 59.38 | element 10, asphere |
| 19 | -8.227 | 1.2 | 1.804 / 46.57 | element 11 |
| 20 | -47.738 | d20 | air |  |
| 21 | -7.628 | 0.7 | 1.72916 / 54.68 | element 12 |
| 22 | -17.465 | d22 | air |  |
| 23 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.86787E-05 | 6.42771E-07 | 1.41627E-10 | 0 |
| 7 | 0 | -3.62299E-05 | 5.99754E-07 | 0 | 0 |
| 10 | 0 | -8.77871E-06 | 1.62821E-07 | 0 | 0 |
| 18 | 0 | -4.75946E-05 | 5.716E-07 | -1.3768E-08 | 8.46515E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.65 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 24.1 | mm | 0.0964 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 41.47 | mm | 0.166 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
