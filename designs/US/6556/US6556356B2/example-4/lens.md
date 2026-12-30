# Zoom lens, 15 elements, 28.8 to 291 mm, f/3.7 to 5.8

- lens: US6556356B2/example-4
- source: US6556356B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 291
- f_number: 3.7 to 5.8
- half_field_deg: 38.02 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements and 2
aspheric surfaces. The focal length is 28.8 to 291 mm at f/3.7 to 5.8, with a half field of 38.02 to
4.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 | d23 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.7 | 38.015 | 3.1536 | 29.1283 | 6.3125 | 39.25575 |
| 2 | 84.59 | 4.98 | 13.86 | 29.5383 | 14.9051 | 2.3106 | 71.096769 |
| 3 | 291 | 5.8 | 4.135 | 58.1569 | 2.4 | 1 | 97.995436 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.5168 / 64.2 |  |
| 2 | infinity | 3.87 | air |  |
| 3 | 88.1069 | 2.1 | 1.84666 / 23.78 | element 1 |
| 4 | 60.2091 | 8.65 | 1.603 / 65.47 | element 2 |
| 5 | -7599.3615 | 0.1 | air |  |
| 6 | 70.5877 | 3.65 | 1.497 / 81.61 | element 3 |
| 7 | 152.8294 | d7 | air |  |
| 8 | 128.8767 | 0.3 | 1.55281 / 37.63 | element 4, asphere |
| 9 | 117.8333 | 1.6 | 1.83481 / 42.72 | element 5 |
| 10 | 17.9048 | 6.2 | air |  |
| 11 | -39.5006 | 1 | 1.804 / 46.58 | element 6 |
| 12 | 98.1734 | 0.1 | air |  |
| 13 | 39.7284 | 4.5 | 1.84666 / 23.78 | element 7 |
| 14 | -42.0261 | 1.05 | air |  |
| 15 | -25.4767 | 1 | 1.755 / 52.32 | element 8 |
| 16 | -287.9484 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 32.3616 | 4.2 | 1.603 / 65.47 | element 9 |
| 19 | -331.8602 | 0.1 | air |  |
| 20 | 31.012 | 5.45 | 1.497 / 81.61 | element 10 |
| 21 | -66.603 | 1 | air |  |
| 22 | -38.6691 | 1 | 1.8061 / 33.27 | element 11 |
| 23 | 100 | d23 | air |  |
| 24 | 32.1961 | 5.8 | 1.58913 / 61.18 | element 12, asphere |
| 25 | -40.6126 | 2.85 | air |  |
| 26 | 56.0104 | 2.05 | 1.83481 / 42.72 | element 13 |
| 27 | 21.8451 | 3.55 | air |  |
| 28 | 59.6688 | 7.2 | 1.58144 / 40.75 | element 14 |
| 29 | -13.3333 | 1 | 1.83481 / 42.72 | element 15 |
| 30 | -83.1316 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 10 | 3.417E-06 | 2.4418E-09 | -3.5111E-11 | 1.7907E-13 |
| 24 | -6.7212 | 1.0672E-05 | -4.7687E-08 | 1.6611E-10 | -2.336E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.2561 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 84.59 | mm | 0.338 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 71.0977 | mm | 0.284 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 291 | mm | 1.16 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 97.9981 | mm | 0.392 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
