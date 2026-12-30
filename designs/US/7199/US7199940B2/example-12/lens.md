# Zoom lens, 16 elements, 7.31 to 74.15 mm, f/2.76 to 5.17

- lens: US7199940B2/example-12
- source: US7199940B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.31 to 74.15
- f_number: 2.76 to 5.17
- half_field_deg: 39.555 to 4.335
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and one
aspheric surface. The focal length is 7.31 to 74.15 mm at f/2.76 to 5.17, with a half field of
39.555 to 4.335 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.31 | 2.76 | 39.555 | 2.8 | 22.0612 | 11.1574 | 5.1608 | 1.01218 |
| 2 | 25.9 | 3.89 | 12.265 | 29.9959 | 8.0154 | 2.3439 | 20.8305 | 1.011035 |
| 3 | 74.15 | 5.17 | 4.335 | 48.5802 | 2.5 | 0.5379 | 35.494 | 1.005407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.6426 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 67.7364 | 7.6 | 1.6516 / 58.55 | element 2 |
| 3 | -1028.7917 | 0.16 | air |  |
| 4 | 45.8473 | 5.76 | 1.49782 / 82.52 | element 3 |
| 5 | 109.9865 | d5 | air |  |
| 6 | 65.9247 | 1.2 | 1.83481 / 42.71 | element 4 |
| 7 | 10.9822 | 5 | air |  |
| 8 | -42.7356 | 1.27 | 1.804 / 46.57 | element 5 |
| 9 | 18.4559 | 0.53 | air |  |
| 10 | 16.2393 | 4.32 | 1.84666 / 23.78 | element 6 |
| 11 | -30.7004 | 0.54 | air |  |
| 12 | -20.4028 | 0.8 | 1.804 / 46.57 | element 7 |
| 13 | 99.2103 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 26.0353 | 0.88 | 1.8061 / 40.88 | element 8 |
| 16 | 14.9176 | 3.2 | 1.49782 / 82.52 | element 9 |
| 17 | -39.3491 | 1 | air |  |
| 18 | 19.7164 | 3.19 | 1.48749 / 70.23 | element 10 |
| 19 | -16.7642 | 1.5 | 1.58313 / 59.37 | element 11 |
| 20 | 40.0882 | d20 | air |  |
| 21 | 23.2974 | 4.05 | 1.58913 / 61.25 | element 12 |
| 22 | -36.4868 | 0.1 | air | asphere |
| 23 | 14.9843 | 2.84 | 1.70154 / 41.24 | element 13 |
| 24 | -383.8313 | 0.8 | 1.72825 / 28.46 | element 14 |
| 25 | 10.2279 | d25 | air |  |
| 26 | 26.1278 | 2.5 | 1.757 / 47.82 | element 15 |
| 27 | -500 | 1.2 | 1.84666 / 23.78 | element 16 |
| 28 | 95.9573 | 5.7863 | air |  |
| 29 | infinity | 1.72 | 1.54437 / 70.51 |  |
| 30 | infinity | 0.96 | air |  |
| 31 | infinity | 0.5 | 1.5168 / 64.19 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 1.5525 | 4.2527E-05 | -1.4947E-07 | 4.4089E-09 | -4.6296E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.31 | mm | 0.0292 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.0151 | mm | 0.006 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 25.9 | mm | 0.104 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.015 | mm | 0.0129 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 74.15 | mm | 0.297 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.0151 | mm | 0.0371 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
