# Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.52 to 4.36

- lens: US6483648B1/example-16
- source: US6483648B1
- example: Example 16, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.5
- f_number: 3.52 to 4.36
- half_field_deg: 37.45 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 6
aspheric surfaces. The focal length is 14.36 to 140.5 mm at f/3.52 to 4.36, with a half field of
37.45 to 4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.517 | 37.45 | 0.9 | 13.829 | 1.14 | 17.013 | 32.026652 |
| 2 | 39.998 | 3.64 | 13.9 | 20.182 | 5.713 | 9.817 | 11.229 | 43.979987 |
| 3 | 140.5 | 4.363 | 4 | 35 | 1.122 | 38.094 | 0.15 | 47.579339 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.33 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 46.98 | 8.3 | 1.60311 / 60.64 | element 2 |
| 3 | -1063.508 | 0.1 | air |  |
| 4 | 41.824 | 4.7 | 1.497 / 81.54 | element 3 |
| 5 | 249.075 | d5 | air |  |
| 6 | 135.18 | 0.85 | 1.8044 / 39.59 | element 4, asphere |
| 7 | 14.859 | 5.446 | air |  |
| 8 | -33.108 | 0.85 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 27.342 | 0.1 | air |  |
| 10 | 25.241 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -32.138 | 4.43 | air |  |
| 12 | -20.508 | 0.75 | 1.6968 / 55.53 | element 7 |
| 13 | 51.683 | d13 | air |  |
| 14 | infinity | 0.85 | air | stop |
| 15 | 19.422 | 3.75 | 1.497 / 81.54 | element 8, asphere |
| 16 | -22.918 | d16 | air | asphere |
| 17 | -50.167 | 0.75 | 1.6516 / 58.55 | element 9 |
| 18 | 65.609 | d18 | air |  |
| 19 | 38.189 | 4.98 | 1.497 / 81.54 | element 10 |
| 20 | -20.431 | 0.7 | 1.72151 / 29.23 | element 11 |
| 21 | -49.533 | 0.1 | air |  |
| 22 | 37.598 | 8.681 | 1.497 / 81.54 | element 12, asphere |
| 23 | -148.01 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.9431E-06 | -1.6805E-08 | 2.9386E-10 | 0 |
| 8 | 0 | -8.8064E-06 | -3.8046E-08 | -1.6882E-09 | 4.4823E-12 |
| 15 | 0 | -5.0081E-05 | -6.4167E-08 | 1.8107E-10 | 3.788E-12 |
| 16 | 0 | -7.1882E-06 | -2.3229E-08 | -6.0073E-10 | 3.788E-12 |
| 22 | 0 | -2.0848E-06 | -6.4374E-09 | 3.8678E-11 | 1.6757E-13 |
| 23 | 0 | 1.449E-05 | -1.0858E-08 | 9.0082E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 16 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.026 | mm | 0.128 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 39.998 | mm | 0.16 | printed | lens table of Example 16 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.978 | mm | 0.176 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 140.5 | mm | 0.562 | printed | lens table of Example 16 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.577 | mm | 0.19 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
