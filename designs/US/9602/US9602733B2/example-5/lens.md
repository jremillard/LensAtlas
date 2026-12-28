# Zoom lens, 10 elements, 14.35 to 40.95 mm, f/3.54 to 5.64

- lens: US9602733B2/example-5
- source: US9602733B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.95
- f_number: 3.54 to 5.64
- half_field_deg: 41.66 to 14.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 6 aspheric surfaces. The focal length
is 14.35 to 40.95 mm at f/3.54 to 5.64, with a half field of 41.66 to 14.89 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.54 | 41.655 | 16.45 | 3.02 | 4 |
| 2 | 24.24 | 4.29 | 24.055 | 5.83 | 7.45 | 5.5 |
| 3 | 40.95 | 5.64 | 14.895 | 0.6 | 11.34 | 13.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.128 | 0.8 | 1.854 / 40.39 | element 1, asphere |
| 2 | 12.616 | 3.5 | air | asphere |
| 3 | -48.386 | 0.5 | 1.618 / 63.33 | element 2 |
| 4 | 35.568 | 0.2 | air |  |
| 5 | 17.045 | 1.5 | 1.94595 / 17.98 | element 3 |
| 6 | 28.487 | d6 | air |  |
| 7 | 10.831 | 2.21 | 1.76802 / 49.24 | element 4, asphere |
| 8 | 125.656 | 0.6 | 1.5927 / 35.31 | element 5 |
| 9 | 15.477 | 2 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 12.815 | 0.4 | 1.80518 / 25.42 | element 6 |
| 12 | 8 | 3.51 | 1.497 / 81.54 | element 7 |
| 13 | 93.885 | 0.2 | air | asphere |
| 14 | 17.429 | 1.2 | 1.58313 / 59.38 | element 8 |
| 15 | 108.788 | d15 | air |  |
| 16 | 141.313 | 0.4 | 1.48749 / 70.23 | element 9 |
| 17 | 11.62 | d17 | air | asphere |
| 18 | -23.253 | 3.3 | 1.76802 / 49.24 | element 10 |
| 19 | -15.496 | 12 | air | asphere |
| 20 | infinity | 3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.58338E-05 | 7.43926E-07 | -3.17228E-09 |
| 2 | 0 | -9.02659E-06 | 7.91562E-07 | 6.63653E-09 |
| 7 | 0 | -2.16487E-05 | -2.76441E-07 | 3.52567E-09 |
| 13 | 0 | 1.63113E-04 | 1.77285E-06 | 1.79008E-08 |
| 17 | 0 | 1.47209E-04 | -2.16619E-06 | 0 |
| 19 | 0 | -7.08922E-07 | -2.93531E-08 | 1.09182E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.655 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 40.95 | mm | 0.164 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
