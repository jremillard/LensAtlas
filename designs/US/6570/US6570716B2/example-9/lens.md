# Zoom lens, 8 elements, 29.019 to 101.492 mm, f/4.96 to 12.8

- lens: US6570716B2/example-9
- source: US6570716B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.019 to 101.492
- f_number: 4.96 to 12.8
- half_field_deg: 36.59 to 12.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera comprising
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 29.019 to 101.492 mm at
f/4.96 to 12.8, with a half field of 36.59 to 12.11 degrees. The table gives 3 positions.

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
| 1 | 29.019 | 4.96 | 36.595 | 13.15 | 6.552842 |
| 2 | 55.013 | 8 | 21.705 | 5.6 | 31.722166 |
| 3 | 101.492 | 12.8 | 12.105 | 1.74 | 76.706494 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.529 | 2.5 | 1.788 / 47.37 | element 1 |
| 2 | -371.916 | 0.2 | air |  |
| 3 | 23.006 | 2.28 | 1.6668 / 33.05 | element 2 |
| 4 | 1092733.714 | 0.71 | air |  |
| 5 | -36.507 | 1.2 | 1.8061 / 40.92 | element 3 |
| 6 | 19.717 | 3.46 | 1.497 / 81.54 | element 4 |
| 7 | -21.069 | 0.2 | air |  |
| 8 | 15.991 | 4.77 | 1.51633 / 64.14 | element 5, asphere |
| 9 | -20.058 | 1 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | -46.074 | 2 | 1.58423 / 30.5 | element 6, asphere |
| 12 | -37.156 | 0.2 | air |  |
| 13 | -59.125 | 2.3 | 1.58144 / 40.75 | element 7 |
| 14 | -27.91 | 3.91 | air |  |
| 15 | -10.5 | 1.6 | 1.741 / 52.64 | element 8 |
| 16 | -116.877 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -2.18073E-05 | -4.94959E-07 | -3.35535E-10 | -5.46022E-12 |
| 9 | 0 | 8.07402E-05 | -1.15155E-06 | 8.49111E-09 | 3.08144E-11 |
| 11 | -116.957 | -7.11936E-05 | 1.77682E-06 | -1.31526E-08 | 8.4803E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.019 | mm | 0.116 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.56 | mm | 0.0262 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 55.013 | mm | 0.22 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.74 | mm | 0.127 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 101.492 | mm | 0.406 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.77 | mm | 0.307 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 11, A8. The table gives 1.31526E-08, and this file uses -1.31526E-08
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 4 times smaller, and over the field about 7 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
