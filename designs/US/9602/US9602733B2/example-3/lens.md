# Zoom lens, 7 elements, 12.62 to 36.34 mm, f/3.79 to 6.79

- lens: US9602733B2/example-3
- source: US9602733B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.62 to 36.34
- f_number: 3.79 to 6.79
- half_field_deg: 45.2 to 16.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 4 aspheric surfaces. The focal length
is 12.62 to 36.34 mm at f/3.79 to 6.79, with a half field of 45.2 to 16.74 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 12.62 | 3.79 | 45.195 | 21.53 | 2.12 | 4.94 |
| 2 | 21.41 | 4.89 | 27.73 | 8.08 | 5.14 | 10 |
| 3 | 36.34 | 6.79 | 16.74 | 0.3 | 9.04 | 19.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 552.578 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 10.779 | 5.61 | air | asphere |
| 3 | 24.113 | 3.2 | 1.92286 / 18.9 | element 2 |
| 4 | 55.21 | d4 | air |  |
| 5 | 13.515 | 3.42 | 1.7432 / 49.34 | element 3, asphere |
| 6 | 126.166 | 1.5 | air | asphere |
| 7 | infinity | 2.27 | air | stop |
| 8 | 22.477 | 0.8 | 1.80518 / 25.42 | element 4 |
| 9 | 7.324 | 3.33 | 1.51823 / 58.9 | element 5 |
| 10 | -22.64 | d10 | air |  |
| 11 | -60.815 | 0.8 | 1.497 / 81.61 | element 6 |
| 12 | 14.816 | d12 | air | asphere |
| 13 | 80.719 | 3.5 | 1.72916 / 54.68 | element 7 |
| 14 | -49.232 | 12.34 | air |  |
| 15 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.996 | 2.27255E-05 | 0 | 0 |
| 5 | 0 | -3.99721E-06 | 0 | 0 |
| 6 | 0 | 5.6934E-05 | 0 | 0 |
| 12 | 0 | 3.98988E-05 | -9.37734E-07 | -7.70573E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.195 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 21.41 | mm | 0.0856 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 36.34 | mm | 0.145 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
