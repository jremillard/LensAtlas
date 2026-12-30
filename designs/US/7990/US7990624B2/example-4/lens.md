# Zoom lens, 13 elements, 5.12 to 119.63 mm, f/2.75 to 5.87

- lens: US7990624B2/example-4
- source: US7990624B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 119.63
- f_number: 2.75 to 5.87
- half_field_deg: 37.09 to 18.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 5.12 to 119.63 mm at
f/2.75 to 5.87, with a half field of 37.09 to 18.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 2.75 | 37.09 | 0.7 | 24.81 | 7.85 | 4.39 | 7.58 | 1.004604 |
| 2 | 12.18 | 3.41 | 18.545 | 15.45 | 12.59 | 4.64 | 7.56 | 11.05 | 1.002257 |
| 3 | 119.63 | 5.87 | 18.545 | 44.85 | 2.88 | 1.18 | 27.58 | 4.44 | 1.033127 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.853 | 1.8 | 1.8061 / 33.3 | element 1 |
| 2 | 37.763 | 6.25 | 1.497 / 81.5 | element 2 |
| 3 | -701.616 | 0.2 | air |  |
| 4 | 36.812 | 4.1 | 1.60311 / 60.6 | element 3 |
| 5 | 146.181 | d5 | air |  |
| 6 | 30.428 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 11.277 | 2.1 | air |  |
| 8 | 48.826 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 8.394 | 3.6 | air | asphere |
| 10 | -22.994 | 0.7 | 1.8061 / 33.3 | element 6 |
| 11 | 316.236 | 0.2 | air |  |
| 12 | 20.671 | 2.4 | 1.92286 / 18.9 | element 7 |
| 13 | -91.802 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 8.949 | 3.2 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -28.863 | 2.7 | air |  |
| 17 | 80.993 | 0.7 | 1.8061 / 33.3 | element 9 |
| 18 | 8.343 | 0.5 | air |  |
| 19 | 13.373 | 0.7 | 2.00069 / 25.5 | element 10 |
| 20 | 7.527 | 2.7 | 1.71999 / 50.2 | element 11 |
| 21 | -30.782 | 0.4 | air |  |
| 22 | -61.127 | 0.7 | 1.6968 / 55.5 | element 12 |
| 23 | 40.314 | 0.3 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | 16.45 | 1.8 | 1.58313 / 59.4 | element 13 |
| 26 | -242.919 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.0830991 | 1.64759E-05 | 1.88717E-07 | 1.53904E-09 | 0 |
| 15 | -0.282137 | -1.46812E-04 | 3.6627E-07 | -9.25941E-08 | 2.12024E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.24 | mm | 0.037 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.18 | mm | 0.0487 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.71 | mm | 0.0508 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 119.63 | mm | 0.479 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.1 | mm | 0.0598 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
