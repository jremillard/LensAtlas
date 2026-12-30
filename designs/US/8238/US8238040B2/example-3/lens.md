# Zoom lens, 17 elements, 27.2 to 143 mm, f/4.5 to 4.2

- lens: US8238040B2/example-3
- source: US8238040B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 27.2 to 143
- f_number: 4.5 to 4.2
- half_field_deg: 39.85 to 8.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus equipped
with zoom optical system and method for manufacturing zoom optical system". It has 17 elements and 3
aspheric surfaces. The focal length is 27.2 to 143 mm at f/4.5 to 4.2, with a half field of 39.85 to
8.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d26 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 27.2 | 4.5 | 39.85 | 2.9 | 24 | 8.3 | 38.559136 |
| 2 | 48.1 | 4.3 | 23.8 | 16 | 13.4 | 2 | 55.549601 |
| 3 | 143 | 4.2 | 8.3 | 44.5 | 1.2 | 1.3 | 70.788639 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.2675 | 2 | 1.84666 / 23.77 | element 1 |
| 2 | 74.2018 | 7.5 | 1.59318 / 67.87 | element 2 |
| 3 | -7189.0015 | 0.1 | air |  |
| 4 | 53.7391 | 5.6 | 1.755 / 52.29 | element 3 |
| 5 | 142.1986 | d5 | air |  |
| 6 | 153.0455 | 1.2 | 1.816 / 46.63 | element 4, asphere |
| 7 | 14.4795 | 8 | air |  |
| 8 | -25.2816 | 1 | 1.795 / 45.3 | element 5 |
| 9 | -53.6682 | 0.1 | air |  |
| 10 | 52.4423 | 4.2 | 1.84666 / 23.77 | element 6 |
| 11 | -32.7813 | 0.5 | air |  |
| 12 | -26.1324 | 1 | 1.8061 / 40.94 | element 7 |
| 13 | 1638.3373 | d13 | air | asphere |
| 14 | 61.1384 | 2.6 | 1.755 / 52.29 | element 8 |
| 15 | -388.3196 | 1.4 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 27.8231 | 3 | 1.84666 / 23.77 | element 9 |
| 18 | 16.9699 | 6.6 | 1.48749 / 70.45 | element 10 |
| 19 | -58.9172 | 0.1 | air |  |
| 20 | 47.2598 | 3.4 | 1.59318 / 67.87 | element 11 |
| 21 | -433.2258 | 1.8 | air |  |
| 22 | -58.5928 | 3.5 | 1.85026 / 32.35 | element 12 |
| 23 | -29.8351 | 1 | 1.755 / 52.29 | element 13 |
| 24 | 80.471 | 3 | air |  |
| 25 | -131.0107 | 1 | 1.713 / 53.89 | element 14 |
| 26 | -943.5177 | d26 | air |  |
| 27 | -1253.2789 | 5.7 | 1.58913 / 61.18 | element 15, asphere |
| 28 | -21.8392 | 0.1 | air |  |
| 29 | -40.9854 | 4 | 1.48749 / 70.45 | element 16 |
| 30 | -28.2678 | 2 | 1.85026 / 32.35 | element 17 |
| 31 | -73.88 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 9.1059E-06 | -2.4672E-08 | 4.7444E-11 | -3.4386E-14 |
| 13 | 0 | -4.3415E-06 | -1.5425E-08 | 8.5264E-12 | -8.7463E-14 |
| 27 | -31 | -2.0188E-05 | -1.5778E-08 | 4.1974E-11 | -1.1273E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.2 | mm | 0.109 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5 | mm | 0.154 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 48.1 | mm | 0.192 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.5 | mm | 0.222 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 143 | mm | 0.572 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.7 | mm | 0.283 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
