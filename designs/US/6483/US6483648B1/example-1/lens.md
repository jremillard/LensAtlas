# Zoom lens, 13 elements, 14.36 to 140.5 mm, f/3.85 to 4.53

- lens: US6483648B1/example-1
- source: US6483648B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.5
- f_number: 3.85 to 4.53
- half_field_deg: 37.05 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 13 elements and 5
aspheric surfaces. The focal length is 14.36 to 140.5 mm at f/3.85 to 4.53, with a half field of
37.05 to 4.1 degrees. The table gives 3 positions.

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
| 1 | 14.36 | 3.851 | 37.05 | 1.2 | 23.4 | 2.969 | 18.964 | 34.027269 |
| 2 | 45.5 | 3.911 | 12.45 | 21.358 | 7.889 | 11.179 | 13.077 | 47.773899 |
| 3 | 140.5 | 4.533 | 4.1 | 34.134 | 1.122 | 37.599 | 1.9 | 48.070226 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.994 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 46.027 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -477.912 | 0.1 | air |  |
| 4 | 38.093 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 147.554 | d5 | air |  |
| 6 | 90.488 | 0.85 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 14.432 | 5.378 | air |  |
| 8 | -29.591 | 0.85 | 1.78386 / 38.09 | element 5, asphere |
| 9 | 33.478 | 0.1 | air |  |
| 10 | 32.89 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -22.731 | 0.536 | air |  |
| 12 | -18.454 | 0.75 | 1.741 / 52.64 | element 7 |
| 13 | 164.135 | d13 | air |  |
| 14 | infinity | 0.85 | air | stop |
| 15 | 21.823 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -25.687 | d16 | air |  |
| 17 | -34.785 | 0.8 | 1.84666 / 23.78 | element 9 |
| 18 | -39.906 | 0.8 | 1.6968 / 55.53 | element 10 |
| 19 | 304.185 | d19 | air |  |
| 20 | 31.932 | 5.823 | 1.497 / 81.54 | element 11 |
| 21 | -34.866 | 0.7 | 1.80518 / 25.42 | element 12 |
| 22 | -358.865 | 0.1 | air |  |
| 23 | 72.193 | 3.533 | 1.60311 / 60.64 | element 13, asphere |
| 24 | -45.125 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.0531E-06 | 3.6708E-09 | 1.91E-10 | 0 |
| 8 | 0 | -8.4129E-06 | -3.0713E-08 | -1.5671E-09 | 1.3072E-11 |
| 15 | 0 | -2.609E-05 | -2.5338E-08 | 1.9102E-10 | -1.7629E-12 |
| 23 | 0 | -6.2426E-06 | -9.1416E-09 | -1.1515E-10 | -2.3728E-14 |
| 24 | 0 | 9.5538E-06 | -6.6795E-09 | -1.3701E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.028 | mm | 0.136 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.777 | mm | 0.191 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 140.5 | mm | 0.562 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.075 | mm | 0.192 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
