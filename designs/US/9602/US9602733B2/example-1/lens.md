# Zoom lens, 8 elements, 14.54 to 41.84 mm, f/3.96 to 6.84

- lens: US9602733B2/example-1
- source: US9602733B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.54 to 41.84
- f_number: 3.96 to 6.84
- half_field_deg: 41.37 to 14.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 8 elements and 4 aspheric surfaces. The focal length
is 14.54 to 41.84 mm at f/3.96 to 6.84, with a half field of 41.37 to 14.63 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.54 | 3.96 | 41.365 | 22.78 | 4.82 | 7.18 |
| 2 | 30.53 | 5.59 | 19.75 | 5.17 | 11.03 | 12.44 |
| 3 | 41.84 | 6.84 | 14.635 | 1.3 | 14 | 18.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.568 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 13 | 4.7 | air |  |
| 3 | -43.642 | 1 | 1.58313 / 59.38 | element 2 |
| 4 | 39.571 | 0.3 | air |  |
| 5 | 22.024 | 2.74 | 1.84666 / 23.78 | element 3 |
| 6 | 70.155 | d6 | air |  |
| 7 | 11.48 | 2.62 | 1.8061 / 40.92 | element 4, asphere |
| 8 | 17.915 | 1.5 | air | asphere |
| 9 | infinity | 1.2 | air | stop |
| 10 | 35.545 | 1 | 1.80518 / 25.42 | element 5 |
| 11 | 11.913 | 2.88 | 1.59201 / 67.02 | element 6 |
| 12 | -16.863 | d12 | air |  |
| 13 | -754.403 | 1 | 1.52542 / 55.78 | element 7 |
| 14 | 13.413 | d14 | air | asphere |
| 15 | 169.036 | 3.98 | 1.52542 / 55.78 | element 8 |
| 16 | -27.44 | 12.64 | air | asphere |
| 17 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.04519E-04 | 9.46949E-07 | 0 | 0 |
| 8 | 0 | 2.70732E-04 | 2.19929E-06 | 0 | 0 |
| 14 | 0 | -1.22363E-05 | 4.07279E-06 | -2.39287E-07 | 4.55669E-09 |
| 16 | 0 | 8.2566E-06 | -1.07341E-07 | 3.37348E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.54 | mm | 0.0582 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.365 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 30.53 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.84 | mm | 0.167 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
