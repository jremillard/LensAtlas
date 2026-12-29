# Zoom lens, 9 elements, 39.1 to 102 mm, f/4.2 to 8.6

- lens: US5278699A/example-4
- source: US5278699A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 102
- f_number: 4.2 to 8.6
- half_field_deg: 28.3 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 39.1 to 102 mm at f/4.2 to 8.6, with a half field of 28.3 to
11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.2 | 28.3 | 3.11 | 12.9 | 11.283998 |
| 2 | 60 | 5.7 | 19.2 | 7.55 | 7.59 | 25.437506 |
| 3 | 102 | 8.6 | 11.8 | 11.56 | 2.81 | 53.187098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.662 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | -50.643 | 0.2 | air |  |
| 3 | 23.873 | 3.23 | 1.51112 / 60.5 | element 2 |
| 4 | -66.642 | d4 | air |  |
| 5 | -17.642 | 1.4 | 1.83481 / 42.7 | element 3 |
| 6 | 17.642 | 2.18 | 1.72825 / 28.5 | element 4 |
| 7 | -290.344 | 0.2 | air |  |
| 8 | 35.405 | 1.5 | 1.60342 / 38 | element 5 |
| 9 | 9.464 | 3.51 | 1.62299 / 58.1 | element 6 |
| 10 | -217.61 | 0.2 | air |  |
| 11 | 53.188 | 2.93 | 1.58913 / 61.2 | element 7 |
| 12 | -17.646 | d12 | air | asphere |
| 13 | -65.727 | 2.67 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -26.395 | 2.61 | air |  |
| 15 | -10.955 | 1.5 | 1.6968 / 55.5 | element 9 |
| 16 | -768.581 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 6.30085E-05 | -5.16754E-08 | 1.05593E-09 |
| 13 | -1 | 8.0292056E-05 | -1.0800984E-08 | 4.0301527E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.27 | mm | 0.0451 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.45 | mm | 0.102 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.2 | mm | 0.213 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
