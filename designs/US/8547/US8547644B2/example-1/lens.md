# Zoom lens, 10 elements, 18.2 to 43.58 mm, f/3.15 to 5.76

- lens: US8547644B2/example-1
- source: US8547644B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 43.58
- f_number: 3.15 to 5.76
- half_field_deg: 34.62 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with
zoom lens". It has 10 elements and 4 aspheric surfaces. The focal length is 18.2 to 43.58 mm at
f/3.15 to 5.76, with a half field of 34.62 to 17.4 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.15 | 34.62 | 13.81 | 5.43 | 3.38 |
| 2 | 31.19 | 4.44 | 23.65 | 4.23 | 6.19 | 10.14 |
| 3 | 43.58 | 5.76 | 17.4 | 1.07 | 5.95 | 17.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -96.288 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 14.859 | 4.34 | air |  |
| 3 | 21.917 | 2.46 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 35.824 | d4 | air |  |
| 5 | 19.378 | 3.63 | 1.59201 / 67 | element 3, asphere |
| 6 | -37.041 | 0.1 | air |  |
| 7 | 23.428 | 1.93 | 1.55332 / 71.7 | element 4 |
| 8 | -75.05 | 0.8 | 1.84666 / 23.9 | element 5 |
| 9 | 100.131 | 2.19 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -29.976 | 1.4 | 1.73077 / 40.5 | element 6, asphere |
| 12 | 14.572 | 0 | air |  |
| 13 | 14.572 | 3.03 | 1.55332 / 71.7 | element 7 |
| 14 | -12.598 | d14 | air |  |
| 15 | -26.629 | 2.36 | 1.80486 / 24.7 | element 8 |
| 16 | -14.939 | 3.46 | air | asphere |
| 17 | -9.182 | 1.2 | 1.804 / 46.6 | element 9 |
| 18 | -106.903 | d18 | air |  |
| 19 | -88.093 | 3.2 | 1.883 / 40.8 | element 10 |
| 20 | -28.441 | 0.1 | air |  |
| 21 | infinity | 2.36 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.1 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.95173E-06 | 1.86983E-08 | -2.57862E-11 | 5.35818E-13 |
| 5 | 0 | -3.60233E-05 | 6.33323E-08 | -3.15737E-09 | 2.19929E-11 |
| 11 | 0 | -8.49559E-05 | -8.8834E-08 | -1.25196E-08 | 3.31415E-10 |
| 16 | 0 | -1.48553E-05 | -7.01648E-07 | 1.21614E-08 | -1.83716E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 31.19 | mm | 0.125 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 43.58 | mm | 0.174 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
