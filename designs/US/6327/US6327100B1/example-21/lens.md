# Zoom lens, 8 elements, 38.911 to 131.094 mm, f/4.34 to 11.86

- lens: US6327100B1/example-21
- source: US6327100B1
- example: Example 21, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.911 to 131.094
- f_number: 4.34 to 11.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 5
aspheric surfaces. The focal length is 38.911 to 131.094 mm at f/4.34 to 11.86. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 38.911 | 4.336 | not given | 2 | 2.26033 | 9 | 7.118948 |
| 2 | 73.021 | 6.743 | not given | 10.41885 | 1.15781 | 4.00982 | 25.590647 |
| 3 | 131.094 | 11.863 | not given | 14.7653 | 2.34714 | 0.95 | 56.320645 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.6969 | 2 | 1.51693 / 66.31 | element 1, asphere |
| 2 | -62.3828 | 0.1 | air |  |
| 3 | -64.9369 | 1 | 1.79441 / 43.22 | element 2 |
| 4 | 51.6467 | d4 | air |  |
| 5 | -30.8971 | 0.8975 | 1.498 / 80.2 | element 3, asphere |
| 6 | 210.4975 | 1.0453 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 18.6356 | 5.6801 | 1.84476 / 23.95 | element 4 |
| 9 | 10.717 | 4.5319 | 1.57302 / 59.44 | element 5 |
| 10 | -17.2268 | d10 | air | asphere |
| 11 | -11.704 | 0.5 | 1.7725 / 49.6 | element 6, asphere |
| 12 | 398.6733 | 0.354 | air |  |
| 13 | -234.3182 | 4.7272 | 1.72825 / 28.46 | element 7 |
| 14 | -14.4914 | 0.4037 | air |  |
| 15 | -12.8026 | 1.5 | 1.67114 / 58.23 | element 8, asphere |
| 16 | -76.9428 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.0637E-06 | 2.1306E-09 | 1.0394E-09 | -1.202E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 7.8963E-05 | -1.233E-07 | 2.0248E-09 | -1.3898E-11 |
| 11 | 0 | 8.889E-05 | 6.3801E-07 | -7.8462E-09 | -4.377E-11 |
| 15 | 0 | 2.1323E-05 | 7.9708E-08 | -1.2854E-08 | 4.1007E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.911 | mm | 0.156 | printed | lens table of Example 21 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.119 | mm | 0.0285 | printed | lens table of Example 21 in text.md |
| f_2 | focal length | position 2 | 73.021 | mm | 0.292 | printed | lens table of Example 21 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.59 | mm | 0.102 | printed | lens table of Example 21 in text.md |
| f_3 | focal length | position 3 | 131.094 | mm | 0.524 | printed | lens table of Example 21 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.318 | mm | 0.225 | printed | lens table of Example 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
