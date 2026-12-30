# Zoom lens, 13 elements, 14.779 to 147.778 mm, f/3.63 to 4.55

- lens: US6483648B1/example-8
- source: US6483648B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.779 to 147.778
- f_number: 3.63 to 4.55
- half_field_deg: 36.25 to 3.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 13 elements and 5
aspheric surfaces. The focal length is 14.779 to 147.778 mm at f/3.63 to 4.55, with a half field of
36.25 to 3.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.779 | 3.626 | 36.25 | 1.2 | 23.4 | 5.051 | 18.868 | 32.000002 |
| 2 | 45.772 | 3.917 | 12.45 | 21.675 | 8.285 | 12.705 | 12.942 | 45.24126 |
| 3 | 147.778 | 4.546 | 3.9 | 35 | 1.122 | 38.777 | 1.9 | 43.580115 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.344 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 46.744 | 7.922 | 1.60311 / 60.64 | element 2 |
| 3 | -524.234 | 0.1 | air |  |
| 4 | 39.015 | 6.758 | 1.497 / 81.54 | element 3 |
| 5 | 149.122 | d5 | air |  |
| 6 | 255.748 | 0.85 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 15.824 | 5.378 | air |  |
| 8 | -31.116 | 0.85 | 1.801 / 34.97 | element 5, asphere |
| 9 | 30.906 | 0.1 | air |  |
| 10 | 29.966 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -20.823 | 0.299 | air |  |
| 12 | -18.374 | 0.8 | 1.741 / 52.64 | element 7 |
| 13 | 92.055 | d13 | air |  |
| 14 | infinity | 0.85 | air | stop |
| 15 | 20.681 | 3.712 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -25.987 | d16 | air |  |
| 17 | -34.514 | 0.8 | 1.84666 / 23.78 | element 9 |
| 18 | -52.76 | 0.8 | 1.6968 / 55.53 | element 10 |
| 19 | 243.654 | d19 | air |  |
| 20 | 29.515 | 6.403 | 1.497 / 81.54 | element 11 |
| 21 | -36.176 | 0.7 | 1.80518 / 25.42 | element 12 |
| 22 | -224.727 | 0.1 | air |  |
| 23 | 64.418 | 3.306 | 1.60311 / 60.64 | element 13, asphere |
| 24 | -58.349 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.4207E-05 | 4.9259E-09 | 1.6629E-10 | 0 |
| 8 | 0 | -1.6351E-05 | -6.4256E-08 | -1.4843E-09 | 1.3925E-11 |
| 15 | 0 | -2.9609E-05 | -3.5786E-08 | 2.9034E-10 | -2.7109E-12 |
| 23 | 0 | -5.7466E-06 | -7.3847E-09 | -1.4914E-10 | -7.3752E-14 |
| 24 | 0 | 1.0931E-05 | -4.7066E-09 | -1.8045E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.779 | mm | 0.0591 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.999 | mm | 0.128 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 45.772 | mm | 0.183 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.239 | mm | 0.181 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 147.778 | mm | 0.591 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.572 | mm | 0.174 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 8, A4. The table gives -1.6351E-06, and this file uses -1.6351E-05
  (another power of ten). Of all changes of one number it makes the picture sharpest: the blur on
  the axis is about 6 times smaller, and over the field about 8 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
