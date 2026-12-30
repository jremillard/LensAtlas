# Zoom lens, 8 elements, 28.989 to 108.458 mm, f/4.96 to 13.6

- lens: US6570716B2/example-10
- source: US6570716B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.989 to 108.458
- f_number: 4.96 to 13.6
- half_field_deg: 36.51 to 11.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera comprising
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 28.989 to 108.458 mm at
f/4.96 to 13.6, with a half field of 36.51 to 11.35 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 28.989 | 4.96 | 36.51 | 13.31 | 6.738931 |
| 2 | 55.967 | 8.2 | 21.38 | 5.5 | 33.300581 |
| 3 | 108.458 | 13.6 | 11.345 | 1.44 | 84.948755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.301 | 1.94 | 1.788 / 47.37 | element 1 |
| 2 | -100.083 | 0.2 | air |  |
| 3 | 29.651 | 2.17 | 1.72151 / 29.23 | element 2 |
| 4 | -130957.022 | 0.95 | air |  |
| 5 | -31.083 | 1.2 | 1.79952 / 42.22 | element 3 |
| 6 | 19.44 | 3.46 | 1.48749 / 70.23 | element 4 |
| 7 | -19.44 | 0.2 | air |  |
| 8 | 15.317 | 4.7 | 1.497 / 81.54 | element 5, asphere |
| 9 | -18.249 | 1 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | -40.0064 | 2 | 1.58423 / 30.5 | element 6, asphere |
| 12 | -36.8826 | 0.2 | air |  |
| 13 | -65.4235 | 2.3 | 1.6398 / 34.46 | element 7 |
| 14 | -26.036 | 3.75 | air |  |
| 15 | -10.5 | 1.6 | 1.741 / 52.64 | element 8 |
| 16 | -155.5367 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.80046E-05 | -5.2145E-07 | 1.0058E-09 | -1.30988E-11 |
| 9 | 0 | 8.77645E-05 | -8.79279E-07 | -6.49028E-09 | 3.37692E-10 |
| 11 | -85.165 | -8.18399E-05 | 1.85051E-06 | -1.224104E-08 | 7.9555E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.989 | mm | 0.116 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.75 | mm | 0.027 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 55.967 | mm | 0.224 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.32 | mm | 0.133 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 108.458 | mm | 0.434 | printed | lens table of Example 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 85.01 | mm | 0.34 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 11, A8. The table gives -1.224104E-05, and this file uses
  -1.224104E-08 (another power of ten). Of all changes of one number it makes the picture sharpest:
  the light on the axis comes to no focus with the printed number, and over the field the blur is
  more than 100 times smaller.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
